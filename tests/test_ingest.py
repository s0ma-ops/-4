import pytest
from src.ingest import normalize_input, NormalizedInput, ValidationError


def test_normalize_input_image():
    """Корректный случай: валидные байты JPEG -> NormalizedInput(kind='image')."""
    jpeg_bytes = b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
    result = normalize_input(jpeg_bytes)
    assert result.kind == "image"
    assert result.data == jpeg_bytes


def test_normalize_input_invalid_format():
    """Ошибочный случай: байты не JPEG/PNG -> ValidationError с понятным текстом."""
    bad_bytes = b'это не картинка, а текст'
    with pytest.raises(ValidationError, match="JPG или PNG"):
        normalize_input(bad_bytes)
