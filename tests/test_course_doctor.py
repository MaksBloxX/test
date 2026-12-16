"""Feature checks for the v2 course doctor."""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from repo_doctor import check


def test_course_passes():
    assert not check(ROOT)


def test_missing_language_and_broken_link_are_reported(tmp_path):
    for folder in ('course', 'en/course'):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    # Local targets referenced by the copied material need not be copied: the test
    # only checks that these two deliberately introduced failures are surfaced.
    victim = tmp_path / 'en/course/01-foundations/01-network-basics-topologies.md'
    victim.unlink()
    bn = tmp_path / 'course/01-foundations/02-osi-tcp-ip.md'
    bn.write_text(bn.read_text(encoding='utf-8') + '\n[bad](does-not-exist.md)\n', encoding='utf-8')
    errors = check(tmp_path)
    assert any('Missing language mirror' in error for error in errors)
    assert any('does-not-exist.md' in error for error in errors)


def test_invalid_toggle_is_reported(tmp_path):
    for folder in ('course', 'en/course'):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    page = tmp_path / 'course/01-foundations/01-network-basics-topologies.md'
    page.write_text('Language: broken\n' + page.read_text(encoding='utf-8'), encoding='utf-8')
    assert any('incorrect language toggle' in error for error in check(tmp_path))
