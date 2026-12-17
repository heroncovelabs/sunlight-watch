"""Minimal CLI entry point for sunlight-watch."""
from __future__ import annotations

import argparse
import sys

from sunlight_watch import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sunlight-watch")
    parser.add_argument("--version", action="version", version=f"sunlight-watch {__version__}")
    parser.parse_args(argv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
