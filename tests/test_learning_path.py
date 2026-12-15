"""Keep the bilingual learning path complete and its local links usable."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LearningPathTests(unittest.TestCase):
    def test_course_book_has_a_complete_sequential_chapter_chain(self):
        text = (ROOT / 'COURSE.md').read_text(encoding='utf-8')
        chapters = re.findall(r'^<a id="chapter-(\d\d)"></a>$', text, re.M)
        self.assertEqual([f'{n:02}' for n in range(1, 29)], chapters)
        for n in range(2, 29):
            self.assertIn(f'](#chapter-{n:02})', text)
        self.assertIn('COURSE.md', (ROOT / 'README.md').read_text(encoding='utf-8'))

    def test_every_core_topic_has_both_languages_in_order(self):
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        rows = re.findall(r'^\| (\d\d) \| .*?\| \[পড়ুন\]\(([^)]+)\) \| \[Read\]\(([^)]+)\) \|$', text, re.M)
        self.assertEqual(list(range(1, 29)), [int(row[0]) for row in rows])
        topics = {str(p.relative_to(ROOT)) for folder in ('lessons', 'ccna-fundamentals')
                  for p in (ROOT / folder).glob('[0-9][0-9]-*.md')}
        self.assertEqual(topics | {'capstone/README.md'}, {row[1] for row in rows})
        for _, bangla, english in rows:
            self.assertEqual('en/' + bangla, english)
            self.assertTrue((ROOT / bangla).is_file(), bangla)
            self.assertTrue((ROOT / english).is_file(), english)
        self.assertEqual('ccna-fundamentals/01-network-basics.md', rows[0][1])
        self.assertEqual('capstone/README.md', rows[-1][1])


if __name__ == '__main__':
    unittest.main()
