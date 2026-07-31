import unittest
import pathlib

PROMPT_FILE = pathlib.Path(__file__).with_name("prompts.yml")


class TestPromptQuality(unittest.TestCase):
    def test_prompt_text_has_no_known_typos(self):
        text = PROMPT_FILE.read_text(encoding="utf-8")
        self.assertNotIn("hersef", text)
        self.assertNotIn("fo your opinion", text)


if __name__ == "__main__":
