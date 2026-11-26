"""
KokoClone Workspace Wrapper
Convenient CLI for zero-shot voice cloning and voiceovers.
"""

import sys
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
KOKOCLONE_DIR = ROOT_DIR / "kokoclone"

# Ensure imports resolve from kokoclone directory
sys.path.insert(0, str(KOKOCLONE_DIR))
os.chdir(str(KOKOCLONE_DIR))

from cli import main

if __name__ == "__main__":
    main()
