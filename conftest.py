"""Ensure the repo root is importable so `profile_diff` and `examples` resolve."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
