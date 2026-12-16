import unittest
from verify_delivery import verify


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.landed, self.head = "a" * 40, "b" * 40
        self.pr = dict(number=1, base=dict(ref="main", repo=dict(full_name="x/y")),
                       merged=True, merge_commit_sha=self.landed)
        self.ref = dict(ref="refs/heads/main", object=dict(type="commit", sha=self.landed))
        self.compare = dict(status="ahead", merge_base_commit=dict(sha=self.landed))
        self.responses = {
            "repos/x/y/pulls/1": self.pr,
            "repos/x/y/git/ref/heads/main": self.ref,
            f"repos/x/y/compare/{self.landed}...{self.head}?per_page=1": self.compare,
        }

    def run_check(self):
        return verify("x/y", 1, self.responses.__getitem__)

    def test_current_and_advanced_main(self):
        self.assertEqual(self.run_check()["status"], "ON_MAIN")
        self.ref["object"]["sha"] = self.head
        self.assertEqual(self.run_check()["main_sha"], self.head)
        self.assertEqual(self.run_check()["status"], "ON_MAIN")

    def test_closed_unmerged_with_preview_sha(self):
        self.pr["merged"] = False
        del self.responses["repos/x/y/git/ref/heads/main"]
        self.assertEqual(self.run_check()["status"], "UNMERGED")

    def test_off_main(self):
        self.ref["object"]["sha"] = self.head
        self.compare["status"] = "diverged"
        self.assertEqual(self.run_check()["status"], "OFF_MAIN")

    def test_wrong_target_and_untrusted_sha(self):
        self.pr["base"]["ref"] = "other"
        with self.assertRaises(ValueError):
            self.run_check()
        self.pr["base"]["ref"] = "main"
        self.pr["merge_commit_sha"] = "1234"
        with self.assertRaises(ValueError):
            self.run_check()

    def test_missing_evidence_does_not_pass(self):
        del self.responses["repos/x/y/git/ref/heads/main"]
        with self.assertRaises(KeyError):
            self.run_check()
