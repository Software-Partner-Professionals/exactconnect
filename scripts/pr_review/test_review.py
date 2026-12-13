"""Offline provider and GitHub simulations. No API credentials required."""

import base64
import copy
import io
import json
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import review as r


def pull(number=7):
    return {"number": number, "state": "open", "draft": False, "labels": [],
            "base": {"sha": "a" * 40, "repo": {"id": 13}},
            "head": {"sha": "b" * 40, "repo": {"id": 13}},
            "title": "Title", "body": "Describe acceptance checks", "changed_files": 1,
            "additions": 2, "deletions": 1}


FILE = {"filename": "doc.md", "patch": "@@ -1,2 +1,3 @@\n a\n-b\n+c\n+d",
        "status": "modified", "additions": 2, "deletions": 1}
PASS = {"verdict": "PASS", "evidence": "doc.md adds d after c.", "findings": []}
FINDING = {"path": "doc.md", "line": 2, "side": "RIGHT", "priority": "P1",
           "impact": "Blocking", "issue": "c is undefined.", "fix": "Define c first."}
FAIL = {"verdict": "FAIL", "evidence": "c is not defined.", "findings": [FINDING]}


class ReviewTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo", "GH_TOKEN": "git-secret",
                                     "OPENAI_API_KEY": "openai-test", "VERTEX_ACCESS_TOKEN": "vertex-test",
                                     "REVIEW_PROJECT": "test-project"}, clear=True)
        env.start()
        self.addCleanup(env.stop)
        self.pr = pull()
        self.reviews, self.comments, self.calls = [], [], []
        self.failure = None
        self.answers = {}
        self.log = io.StringIO()
        capture = redirect_stdout(self.log)
        capture.__enter__()
        self.addCleanup(capture.__exit__, None, None, None)
        api = patch.object(r, "api", side_effect=self.api)
        api.start()
        self.addCleanup(api.stop)

    def api(self, host, path, token, body=None, headers=None):
        if host == "api.github.com":
            return self.github(path, body)
        if host == "api.openai.com":
            model, packet = body["model"], body["input"]
            assert token == "openai-test" and not body["store"] and body["tools"] == []
        else:
            assert host == "aiplatform.googleapis.com" and token == "vertex-test"
            assert path.startswith("/v1/projects/test-project/locations/global/publishers/google/models/")
            assert headers == {"x-goog-user-project": "test-project"}
            model = path.split("/")[-1].split(":")[0]
            packet = body["contents"][0]["parts"][0]["text"]
        self.calls.append((model, packet))
        if self.failure:
            self.failure(model)
        text = json.dumps(self.answers.get(model, PASS))
        session = "private-session-" + model
        if host == "api.openai.com":
            return {"status": "completed", "model": model, "id": session, "output": [
                {"type": "message", "content": [{"type": "output_text", "text": text}]}]}
        return {"responseId": session, "modelVersion": model + "-001", "candidates": [
            {"finishReason": "STOP", "content": {"parts": [{"thought": True}, {"text": text}]}}]}

    def github(self, path, body):
        route = path.split("?")[0]
        if route.endswith("/commits/main"):
            return {"sha": "c" * 40}
        if "/contents/" in path:
            return {"content": base64.b64encode(b"rules").decode()}
        if route.endswith("/pulls"):
            return [copy.deepcopy(self.pr), dict(pull(8), draft=True)]
        if route.endswith("/pulls/7"):
            return copy.deepcopy(self.pr)
        if route.endswith("/files"):
            return [FILE]
        if route.endswith("/comments"):
            return self.comments
        if route.endswith("/reviews"):
            if body is None:
                return self.reviews
            assert body["event"] == "COMMENT"
            row = dict(body, id=len(self.reviews) + 1, user={"login": r.BOT}, state="COMMENTED")
            self.reviews.append(row)
            for comment in body["comments"]:
                self.comments.append(dict(comment, id=len(self.comments) + 1, user=row["user"],
                                          pull_request_review_id=row["id"]))
            return row
        if "/reviews/" in route:
            return self.reviews[int(route.split("/")[-1]) - 1]
        raise AssertionError(path)

    def test_select_ready_and_backfill(self):
        for event in ({}, {"number": 7}, {"inputs": {"pr": "7"}}):
            self.assertEqual(r.select(event), [7])
        with self.assertRaises(r.Blocked):
            r.select({"inputs": {"pr": "7/../../other"}})
        self.pr["draft"] = True
        self.assertEqual(r.select({"number": 7}), [])
        self.pr["draft"] = False
        self.pr["head"]["repo"]["id"] = 42
        self.assertEqual(r.select({}), [])
        self.pr["labels"] = [{"name": "review-models"}]
        self.assertEqual(r.select({}), [7])
        self.pr["state"] = "closed"
        r.run(7)
        self.assertFalse(self.calls)

    def test_pagination(self):
        with patch.object(r, "github", side_effect=[list(range(100)), [100]]) as get:
            self.assertEqual(list(r.pages("pulls")), list(range(101)))
            get.assert_called_with("pulls?per_page=100&page=2")

    def test_identical_packets_private_sessions_and_retries(self):
        os.environ["INCLUDE_SDK"] = "true"
        r.run(7)
        self.assertCountEqual([m for m, _ in self.calls], r.MODELS)
        self.assertEqual(len({packet for _, packet in self.calls}), 1)
        self.assertEqual(len(self.reviews), 4)
        for row in self.reviews:
            self.assertEqual(row["commit_id"], "b" * 40)
            for sha in "abc":
                self.assertIn(sha * 40, row["body"])
        self.assertNotIn("private-session", self.log.getvalue() + str(self.reviews))
        self.assertNotIn("git-secret", str(self.calls))
        r.run(7)
        self.assertEqual(len(self.calls), 4)
        os.environ["GITHUB_EVENT_NAME"] = "schedule"
        self.assertEqual(r.select({}), [])
        self.pr["base"]["sha"] = "d" * 40
        self.assertEqual(r.select({}), [7])
        r.run(7)
        self.pr["head"]["sha"] = "e" * 40
        r.run(7)
        self.assertEqual(len(self.reviews), 12)

    def test_stale_results_never_post(self):
        self.failure = lambda _: self.pr["head"].update(sha="c" * 40)
        with self.assertRaisesRegex(r.Blocked, "changed"):
            r.run(7)
        self.assertFalse(self.reviews)

    def test_missing_provider_retries_only_missing_models(self):
        del os.environ["VERTEX_ACCESS_TOKEN"]
        with self.assertRaises(r.Blocked):
            r.run(7)
        self.assertEqual(len(self.reviews), 2)
        os.environ["VERTEX_ACCESS_TOKEN"] = "vertex-test"
        r.run(7)
        self.assertEqual(len(self.reviews), 4)
        self.assertEqual(len(self.calls), 4)
        self.assertNotIn("PASS", self.calls[-1][1])

    def test_shared_inline_finding_and_failure(self):
        self.answers = {model: FAIL for model in r.MODELS}
        with self.assertRaises(r.Blocked):
            r.run(7)
        self.assertEqual(len(self.comments), 1)
        self.assertIn("P1", self.comments[0]["body"])
        self.assertIn("discussion_r1", self.reviews[3]["body"])
        with self.assertRaises(r.Blocked):
            r.run(7)
        self.assertEqual(len(self.calls), 4)

    def test_no_silent_diff_truncation(self):
        for file in (dict(FILE, additions=3), dict(FILE, patch=None)):
            with self.assertRaises(r.Blocked):
                r.changed_lines(file)
        self.assertEqual(r.changed_lines(FILE)["doc.md", "LEFT", 2], "b")
        self.pr["changed_files"] = 2
        with self.assertRaises(r.Blocked):
            r.run(7)
        self.assertFalse(self.calls)

    def test_reject_unsafe_or_unsupported_verdicts(self):
        for bad in (dict(PASS, evidence=" "), dict(PASS, evidence="![x](https://bad.invalid)"),
                    dict(PASS, verdict="FAIL"), dict(FAIL, verdict="PASS"),
                    dict(FAIL, findings=[dict(FINDING, line=4)]), dict(PASS, extra="untrusted"),
                    dict(FAIL, findings=[dict(FINDING, priority="P9")])):
            with self.subTest(bad=bad), self.assertRaises(r.Blocked):
                r.verify(bad, r.changed_lines(FILE))

    def test_provider_failure_not_published_or_logged(self):
        def fail(model):
            if model == "gemini-4-neon":
                raise TimeoutError("do not log this")
        self.failure = fail
        with self.assertRaises(r.Blocked):
            r.run(7)
        self.assertNotIn("do not log this", self.log.getvalue())
        self.assertEqual(len(self.reviews), 3)
        self.failure = None
        r.run(7)
        self.assertEqual(len(self.calls), 5)

    def test_timeout_after_a_post_reconciles_before_retry(self):
        def timeout(path, body=None):
            result = self.github("/repos/owner/repo/" + path, body)
            if body is not None:
                raise TimeoutError
            return result
        with patch.object(r, "github", side_effect=timeout), self.assertRaises(TimeoutError):
            r.run(7)
        self.assertEqual(len(self.reviews), 1)
        r.run(7)
        self.assertEqual(len(self.reviews), 4)

    def test_copied_receipts_and_empty_replies_do_not_count(self):
        r.run(7)
        self.reviews[0]["user"] = {"login": "contributor"}
        self.reviews[1]["body"] = ""
        r.run(7)
        self.assertEqual(len(self.calls), 6)

    def test_invalid_comment_location_blocks_publication_verification(self):
        self.answers = {model: FAIL for model in r.MODELS}

        def wrong_line(path, body=None):
            row = self.github("/repos/owner/repo/" + path, body)
            if path.startswith("pulls/7/comments?") and row:
                return [dict(row[0], line=1)]
            return row
        with patch.object(r, "github", side_effect=wrong_line), self.assertRaisesRegex(r.Blocked, "discussion"):
            r.run(7)

    def test_provider_identity_and_finish_reason(self):
        for model in r.MODELS:
            for field, value in (("model", "auto"), ("id", " "), ("status", "incomplete")):
                def bad(*args, model=model, field=field, value=value):
                    result = self.api(*args)
                    if model.startswith("gpt"):
                        result[field] = value
                    elif field == "status":
                        result["candidates"][0]["finishReason"] = "MAX_TOKENS"
                    else:
                        result[{"id": "responseId", "model": "modelVersion"}[field]] = value
                    return result
                with patch.object(r, "api", side_effect=bad), self.assertRaises(r.Blocked):
                    r.ask(model, "packet")


if __name__ == "__main__":
    unittest.main()
