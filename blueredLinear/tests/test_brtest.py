"""Tests for blueredLinear/scripts/brtest.py. Reads the real BRtest data in place."""

import re
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from brtest import load_trials, parse_name  # noqa: E402

BR_DIR = Path("/home/sebas/data/blueRedLinear/BRtest")
BLUE_OVERRIDE = {("MET055", 2): np.linspace(0, 1700, 14)}
EXCLUDE = {("MET052", 1, "YF", 2)}


@pytest.fixture(scope="module")
def trials():
    return load_trials(BR_DIR, BLUE_OVERRIDE, EXCLUDE)


def test_parse_name_handles_session_and_L_suffix():
    assert parse_name("MET059") == ("MET059", 1)
    assert parse_name("MET059b") == ("MET059", 2)
    assert parse_name("MET059c") == ("MET059", 3)
    assert parse_name("MET000L") == ("MET000", 1)
    assert parse_name("MET059bL") == ("MET059", 2)
    with pytest.raises(ValueError, match="MET059_old"):
        parse_name("MET059_old")


def test_load_trials_real_data(trials):
    assert trials[["pid", "session"]].drop_duplicates().shape[0] == 18
    s = trials[(trials.pid == "MET059") & (trials.session == 2)]
    assert (s.kind == "base").sum() == 16 and (s.kind == "br").sum() == 56  # 2 filt x 8; 2 filt x 2 rep x 14
    assert sorted(s[s.kind == "br"].blue.unique()) == list(range(0, 2211, 170))
    off = trials[(trials.pid == "MET055") & (trials.session == 2) & (trials.kind == "br")]
    assert np.allclose(sorted(off.blue.unique()), np.linspace(0, 1700, 14))
    assert trials[(trials.pid == "MET052") & (trials.session == 1) & (trials.filt == "YF") & (trials.rep == 2)].empty


def test_load_trials_L_suffix_and_duplicates(tmp_path):
    shutil.copy(BR_DIR / "MET059b.mat", tmp_path / "MET059bL.mat")
    assert set(map(tuple, load_trials(tmp_path)[["pid", "session"]].drop_duplicates().values)) == {("MET059", 2)}
    shutil.copy(BR_DIR / "MET059b.mat", tmp_path / "MET059b.mat")
    with pytest.raises(ValueError, match="MET059"):
        load_trials(tmp_path)


def test_load_trials_empty_folder_raises(tmp_path):
    with pytest.raises(FileNotFoundError, match=re.escape(str(tmp_path))):
        load_trials(tmp_path)
