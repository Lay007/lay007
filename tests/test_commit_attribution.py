"""Regression tests for the shared commit-attribution guard."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_commit_attribution import find_forbidden_identities, find_forbidden_trailers


class AttributionTests(unittest.TestCase):
    def test_ai_coauthors_are_rejected(self):
        for line in (
            "Co-authored-by: Claude <noreply@anthropic.com>",
            "Co-authored-by: ChatGPT <noreply@openai.com>",
            "Co-authored-by: GitHub Copilot <copilot@github.com>",
            "Generated with Codex",
        ):
            with self.subTest(line=line):
                self.assertTrue(find_forbidden_trailers("Fix\n\n" + line + "\n"))

    def test_plain_prose_is_allowed(self):
        self.assertEqual(find_forbidden_trailers("Document Claude and Codex comparison"), ())

    def test_human_and_dependabot_are_allowed(self):
        self.assertEqual(find_forbidden_identities(
            "Alexander", "35570696+Lay007@users.noreply.github.com",
            "GitHub", "noreply@github.com"), ())
        self.assertEqual(find_forbidden_trailers(
            "Update deps\nCo-authored-by: dependabot[bot] <support@github.com>"), ())

    def test_ai_identity_is_rejected(self):
        fields = find_forbidden_identities(
            "Human", "human@example.org", "OpenAI Codex", "noreply@openai.com")
        self.assertEqual(len(fields), 2)


if __name__ == "__main__":
    unittest.main()
