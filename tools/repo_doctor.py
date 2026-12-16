#!/usr/bin/env python3
"""Validate the bilingual v2 course without modifying the repository."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[[^\]]*\]\(([^)]+)\)')
TOGGLE = re.compile(r'^Language: .*?\]\(([^)]+)\)')
LESSON = re.compile(r'^(\d{2})-.*\.md$')


def check(root: Path) -> list[str]:
    errors: list[str] = []
    bn, en = root / 'course', root / 'en' / 'course'
    if not bn.is_dir() or not en.is_dir():
        return ['Missing course or en/course directory']
    bpaths = {p.relative_to(bn) for p in bn.rglob('*.md')}
    epaths = {p.relative_to(en) for p in en.rglob('*.md')}
    for p in sorted(bpaths ^ epaths):
        errors.append(f'Missing language mirror: {p}')
    lessons = sorted(p for p in bpaths if LESSON.match(p.name))
    numbers = [int(LESSON.match(p.name).group(1)) for p in lessons]
    if sorted(numbers) != list(range(1, 31)):
        errors.append('Expected exactly one lesson for each number 01–30')
    modules = {p.parts[0] for p in lessons if len(p.parts) > 1}
    if len(modules) != 8:
        errors.append(f'Expected 8 lesson modules, found {len(modules)}')
    for rel in sorted(bpaths & epaths):
        for base, other in ((bn, en), (en, bn)):
            path = base / rel
            text = path.read_text(encoding='utf-8')
            first = text.splitlines()[0] if text else ''
            toggle = TOGGLE.match(first)
            if not toggle or (path.parent / toggle.group(1)).resolve() != (other / rel).resolve():
                errors.append(f'{path.relative_to(root)}: missing or incorrect language toggle')
            if rel.name != 'README.md' and ('```text\n' not in text or text.count('<details>') < 3):
                errors.append(f'{path.relative_to(root)}: missing text diagram or at least 3 quiz/details sections')
            # Ignore examples inside fenced code blocks; check Markdown links elsewhere.
            prose = re.sub(r'(?ms)^\s*(```|~~~).*?^\s*\1\s*$', '', text)
            for match in LINK.finditer(prose):
                dest = match.group(1).strip().split()[0].strip('<>')
                parts = urlsplit(dest)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                target = (path.parent / unquote(parts.path)).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():
                    errors.append(f'{path.relative_to(root)}: broken local link: {dest}')
    return errors


def main() -> int:
    errors = check(ROOT)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('v2 course doctor: 30 numbered lessons, 8 modules, mirrors, toggles and local links OK')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
