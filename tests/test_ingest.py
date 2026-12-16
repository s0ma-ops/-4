# tests/test_ingest.py
import pytest
from src.ingest import normalize_input, ValidationError, NormalizedInput


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from src.ingest import normalize_input, ValidationError, NormalizedInput


def test_normalize_valid_image():
    img_bytes = b'\x89PNG\r\n\x1a\n' + b'\x00' * 100
    result = normalize_input(img_bytes)
    assert isinstance(result, NormalizedInput)
    assert result.kind == "image"
    assert result.data == img_bytes


def test_normalize_valid_url():
    url = "https://marketplace.ru/item/123"
    result = normalize_input(url)
    assert result.kind == "url"
    assert result.url == url


def test_normalize_too_large_image():
    big_img = b'\x00' * (6 * 1024 * 1024)
    with pytest.raises(ValidationError) as exc:
        normalize_input(big_img)
    assert "лимит 5 МБ" in str(exc.value)


def test_normalize_invalid_url():
    with pytest.raises(ValidationError):
        normalize_input("ftp://example.com/file.jpg")
