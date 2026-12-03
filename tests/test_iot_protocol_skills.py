import os
import re
import unittest


class TestStrixIoTProtocolSkills(unittest.TestCase):
    def setUp(self):
        self.skills_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "strix", "skills", "protocols")
        )

    def test_iot_protocol_skills_exist_and_have_valid_frontmatter(self):
        expected = ["iot_mqtt.md", "iot_modbus_ics.md", "iot_coap_matter.md"]
        for fname in expected:
            path = os.path.join(self.skills_dir, fname)
            self.assertTrue(os.path.exists(path), f"Missing skill file: {fname}")
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.assertTrue(content.startswith("---\n"), f"{fname} missing YAML frontmatter")
            self.assertRegex(content, r"(?m)^name:\s+\S+")
            self.assertRegex(content, r"(?m)^description:\s+.+")
            self.assertIn("## ", content)


if __name__ == "__main__":
    unittest.main()
