#!/usr/bin/env python3
"""Compatibility entry point for the retained quiz_trainer implementation."""
from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[1] / 'scripts' / 'quiz_trainer.py'), run_name='__main__')
