import subprocess
import sys

import hypothesis.extra.hypofuzz
import pytest


def test_import_warns_and_points_to_hypothesis():
    sys.modules.pop("hypofuzz", None)
    with pytest.warns(DeprecationWarning, match=r"hypothesis\[fuzz\]"):
        import hypofuzz  # noqa: F401


def test_reexports_the_function_from_hypothesis():
    with pytest.warns(DeprecationWarning):
        sys.modules.pop("hypofuzz", None)
        import hypofuzz
    from hypofuzz.detection import in_hypofuzz_run

    assert hypofuzz.in_hypofuzz_run is hypothesis.extra.hypofuzz.in_hypofuzz_run
    assert in_hypofuzz_run is hypothesis.extra.hypofuzz.in_hypofuzz_run
    assert in_hypofuzz_run() is False


def test_fuzz_command_comes_from_hypothesis():
    out = subprocess.check_output(["hypothesis", "fuzz", "--help"], text=True)
    assert "coverage-guided fuzzer" in out
