import unittest
from pathlib import Path


class TestPrompts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        here = Path(__file__).resolve().parent
        rel_path = Path(
            "agent/nmgr-config-store/patient-intake-nemoguard-response-customization/prompts.yml"
        )
        search = here
        while search != search.parent:
            candidate = search / rel_path
            if candidate.exists():
                cls.prompts_text = candidate.read_text()
                return
            search = search.parent
        raise FileNotFoundError(f"Could not locate prompts.yml relative to {here}")

    def test_no_typos_in_safety_categories(self):
        self.assertNotIn("hersef", self.prompts_text)
        self.assertNotIn("fo your opinion", self.prompts_text)
        self.assertIn("for your opinion", self.prompts_text)

    def test_output_safety_conversation_format(self):
        self.assertNotIn("response: agent: {{ bot_response }}", self.prompts_text)

