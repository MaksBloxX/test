"""Checks for the v2 lessons migrated so far, not course-completion claims."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CourseMirrorTests(unittest.TestCase):
    def test_mirrors_toggles_and_text_diagrams(self):
        bn_root = ROOT / 'course'
        en_root = ROOT / 'en/course'
        bn = {p.relative_to(bn_root) for p in bn_root.rglob('*.md')}
        en = {p.relative_to(en_root) for p in en_root.rglob('*.md')}
        self.assertEqual(bn, en)
        for relative in bn:
            for path, target in ((bn_root / relative, en_root / relative),
                                 (en_root / relative, bn_root / relative)):
                text = path.read_text(encoding='utf-8')
                toggle = re.match(r'Language: .*?\]\(([^)]+)\)', text)
                self.assertIsNotNone(toggle, path)
                self.assertEqual(target.resolve(), (path.parent / toggle.group(1)).resolve())
                self.assertFalse(re.search(r'!\[[^]]*\]\(', text), path)
                if path.name != 'README.md':
                    self.assertIn('```text\n', text)
                    self.assertGreaterEqual(text.count('<details>'), 5)


if __name__ == '__main__':
    unittest.main()
