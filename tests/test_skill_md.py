import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")


def frontmatter():
    with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, "SKILL.md must start with a --- frontmatter block"
    return dict(line.split(": ", 1) for line in m.group(1).splitlines())


class SkillMdTest(unittest.TestCase):
    def test_name(self):
        self.assertEqual(frontmatter()["name"], "hoi-dong-ao")

    def test_description_is_yaml_safe_plain_scalar(self):
        desc = frontmatter()["description"]
        # An unquoted YAML value may not contain ": " or " #", or the loader breaks.
        self.assertNotIn(": ", desc)
        self.assertNotIn(" #", desc)
        self.assertLessEqual(len(desc), 1024)

    def test_referenced_files_exist(self):
        with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as f:
            text = f.read()
        for rel in set(re.findall(r"`((?:references|scripts)/[\w.-]+)`", text)):
            self.assertTrue(os.path.exists(os.path.join(ROOT, rel)), rel)


if __name__ == "__main__":
    unittest.main()
