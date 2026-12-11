"""HypoFuzz is now part of Hypothesis.

This package only exists so that code which imports ``hypofuzz`` keeps working.
Install ``hypothesis[fuzz]`` and import from ``hypothesis.extra.hypofuzz`` instead.
"""

import warnings

from hypothesis.extra.hypofuzz import in_hypofuzz_run

__version__ = "26.12.01"
__all__: list[str] = ["in_hypofuzz_run"]

warnings.warn(
    "HypoFuzz is now part of Hypothesis, and the `hypofuzz` package is no longer "
    "needed.  Install `hypothesis[fuzz]`, replace `hypofuzz` with "
    "`hypothesis.extra.hypofuzz` in your imports, and then uninstall `hypofuzz`.",
    DeprecationWarning,
    stacklevel=2,
)
