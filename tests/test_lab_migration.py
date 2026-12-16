"""Staged resources must remain byte-identical to their retained originals."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_packet_tracer_copies_match_originals():
    originals = sorted((ROOT / 'pkt-files').rglob('*.pkt'))
    staged = sorted((ROOT / 'labs/pkt').rglob('*.pkt'))
    assert len(originals) == len(staged) == 18
    for source in originals:
        target = ROOT / 'labs/pkt' / source.relative_to(ROOT / 'pkt-files')
        assert target.read_bytes() == source.read_bytes(), str(source)


def test_fault_scripts_match_originals():
    originals = sorted((ROOT / 'pkt-files/troubleshooting').glob('*.ios'))
    staged = sorted((ROOT / 'labs/faults').glob('*.ios'))
    assert len(originals) == len(staged) == 6
    for source in originals:
        assert (ROOT / 'labs/faults' / source.name).read_bytes() == source.read_bytes()


def test_capstone_plan_and_configs_match_originals():
    files = [ROOT / 'capstone/plan.json', *sorted((ROOT / 'capstone/configs').glob('*.txt'))]
    assert len(files) == 10
    for source in files:
        assert (ROOT / 'labs/configs/capstone' / source.name).read_bytes() == source.read_bytes()
