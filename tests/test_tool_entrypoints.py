"""New entry points delegate without changing legacy CLI behavior."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_entrypoints_match_legacy_help():
    for name in ('subnet_calculator', 'ios_config_generator', 'quiz_trainer',
                 'lab_writer', 'capstone_config_generator'):
        outputs = []
        for folder in ('scripts', 'tools'):
            result = subprocess.run([sys.executable, str(ROOT / folder / f'{name}.py'), '--help'],
                                    capture_output=True, text=True, check=True)
            outputs.append(result.stdout)
        assert outputs[0] == outputs[1], name
