#!/usr/bin/env python3
from pathlib import Path
from tempfile import TemporaryDirectory

from mover import clean_name, move_completed


def test_clean_name():
    assert clean_name("Game [FitGirl Repack]") == "Game"
    assert clean_name("Game [FitGirl HV Repack]") == "Game"
    assert clean_name("Game [FitGirl Repack].iso") == "Game.iso"
    assert clean_name("[FitGirl Repack]") == "[FitGirl Repack]"


def test_move_completed():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        completed = root / "_Completed"
        completed.mkdir()
        (completed / "Game [FitGirl Repack]").mkdir()
        (root / "Existing").mkdir()
        (completed / "Existing [FitGirl HV Repack]").mkdir()

        assert move_completed(root) == 2
        assert (root / "Game").is_dir()
        assert (root / "Existing").is_dir()
        assert (root / "Existing (2)").is_dir()
        assert not any(completed.iterdir())


if __name__ == "__main__":
    test_clean_name()
    test_move_completed()
    print("ok")
