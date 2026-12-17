from main import ENTRY, write_entry


def test_character_bounds():
    assert 1 <= len(ENTRY) <= 800


def test_word_count():
    assert 40 <= len(ENTRY.split()) <= 140


def test_exact_measurements_and_safety():
    for token in ("600 ml", "24 g", "6 g", "45", "60 minutes"):
        assert token in ENTRY
    assert "Room scent only" in ENTRY
    assert "do not drink or apply to skin" in ENTRY
    assert "never leave unattended" in ENTRY


def test_trailing_newline(tmp_path):
    target = tmp_path / "entry.txt"
    written = write_entry(str(target))
    data = open(written, "rb").read()
    assert data.endswith(b"\n")
    assert not data.endswith(b"\n\n")
    assert data.decode("utf-8").rstrip("\n") == ENTRY
