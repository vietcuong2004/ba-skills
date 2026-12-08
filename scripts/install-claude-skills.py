"""Compatibility entry point for installing the Claude Code bundle."""

from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    run_path(str(Path(__file__).with_name("install-skills.py")), run_name="__main__")
