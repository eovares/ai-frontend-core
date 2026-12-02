#!/usr/bin/env python3
"""
agents-manager.py - Universal Agent Resource Manager CLI entrypoint for .agents/

Thin backward-compatible entrypoint delegating to the modular stdlib package
under `.agents/scripts/ai_core/` while re-exporting symbols for scripts and tests.
"""

import sys
from pathlib import Path

_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from ai_core import *  # noqa: E402, F401, F403
from ai_core import build_parser, main  # noqa: E402

if __name__ == "__main__":
    main()
