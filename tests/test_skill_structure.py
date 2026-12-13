import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SkillStructure(unittest.TestCase):
    def test_name(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\n"))
        self.assertRegex(skill, r"(?m)^name: crayon-english-teaching$")
        self.assertRegex(skill, r"(?m)^description: .+")
        for ref in re.findall(r"`(references/[^\s`]+)`", skill):
            self.assertTrue((ROOT / ref).is_file(), ref)

    def test_agent(self):
        config = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Crayon 英语教学"', config)
        self.assertIn("$crayon-english-teaching", config)
        self.assertFalse((ROOT / "agent/openai.yaml").exists())

    def test_phonics_examples(self):
        phonics = (ROOT / "references/phonics-audio.md").read_text(encoding="utf-8")
        for example in ("hat /h/ /æ/ /t/", "jab /dʒ/ /æ/ /b/", "jam /dʒ/ /æ/ /m/"):
            self.assertIn(example, phonics)

if __name__ == "__main__":
    unittest.main()
