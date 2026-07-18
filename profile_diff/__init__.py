"""profile_diff — a stdlib-only CPU + memory profiler and PR performance-diff tool.

The package exposes three cohesive pieces, each usable from the command line via
``python -m profile_diff <subcommand>``:

* :mod:`profile_diff.profiler` — run a target (pytest suite, script, or callable)
  under :mod:`cProfile` and :mod:`tracemalloc` and emit a stable JSON report.
* :mod:`profile_diff.diff` — compare two JSON reports and render a deterministic
  Markdown / text / JSON performance diff.
* :mod:`profile_diff.comment` — post or update a single PR comment with the diff,
  using the GitHub REST API over :mod:`urllib.request` (transport injectable).

Everything here relies only on the Python standard library.
"""

from __future__ import annotations

__version__ = "0.1.0"

#: Schema version stamped into every report produced by :mod:`profile_diff.profiler`.
SCHEMA_VERSION = 1

#: Hidden HTML marker used to identify (and later update) our own PR comment.
MARKER = "<!-- profile-diff-action -->"

__all__ = ["__version__", "SCHEMA_VERSION", "MARKER"]
