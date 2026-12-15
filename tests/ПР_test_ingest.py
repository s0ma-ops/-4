# tests/test_ingest.py
import pytest
from src.ingest import normalize_input
<<<<<<< Updated upstream
=======


>>>>>>> Stashed changes
def test_normalize_input_image():
    raw = b"\x89PNG\r\n\x1a\n" + b"\x00" * 100
    r = normalize_input(raw)
    assert r["kind"] == "image" and r["data"] == raw and r["url"] is None


def test_normalize_input_oversized_image():
    raw = b"\x89PNG\r\n\x1a\n" + b"\x00" * (5 * 1024 * 1024 + 1)
    with pytest.raises(ValueError):
        normalize_input(raw)


def test_normalize_input_invalid_type():
    with pytest.raises(ValueError):
        normalize_input(123)
