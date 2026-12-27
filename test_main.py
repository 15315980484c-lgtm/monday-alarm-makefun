import pathlib

from main import ENTRY


def test_entry_within_gate():
    assert 1 <= len(ENTRY) <= 160
    assert ENTRY.strip()


def test_entry_target_length():
    assert 90 <= len(ENTRY) <= 150


def test_entry_is_one_line():
    assert "\n" not in ENTRY


def test_entry_has_number_and_punchline_last():
    assert "7:00" in ENTRY
    assert "23 minutes" in ENTRY
    assert ENTRY.endswith("emergency contact at work.")


def test_entry_txt_matches():
    text = pathlib.Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
    assert text == ENTRY
