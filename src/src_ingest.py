from dataclasses import dataclass
from typing import Union
from urllib.parse import urlparse


class ValidationError(Exception):
    """Ошибка валидации входных данных."""
    pass


@dataclass(frozen=True)
class NormalizedInput:
    """
    Нормализованное представление входа.
    kind: 'image' | 'url'
    data: байты изображения (для kind='image')
    url: строка ссылки (для kind='url')
    """
    kind: str
    data: bytes = b''
    url: str = ''


def normalize_input(raw: Union[bytes, str]) -> NormalizedInput:
    """
    Приём и нормализация входа: фото -> NormalizedInput(kind='image',
    data=...), ссылка -> NormalizedInput(kind='url', url=...).
    При неверном формате/размере -> ValidationError с понятным текстом.
    """
    if isinstance(raw, bytes):
        max_size = 5 * 1024 * 1024  # 5 МБ
        if len(raw) > max_size:
            raise ValidationError(
                f"Размер файла превышает лимит "
                f"{max_size // (1024 * 1024)} МБ"
            )
        if not (
            raw.startswith(b'\xff\xd8\xff') or
            raw.startswith(b'\x89PNG\r\n\x1a\n')
        ):
            raise ValidationError(
                "Файл должен быть в формате JPG или PNG"
            )
        return NormalizedInput(kind="image", data=raw)

    if isinstance(raw, str):
        raw = raw.strip()
        if not raw:
            raise ValidationError("Ссылка не может быть пустой")
        parsed = urlparse(raw)
        if not parsed.scheme or not parsed.netloc:
            raise ValidationError(
                "Некорректный формат URL. Укажите полную ссылку "
                "с http/https."
            )
        allowed_domains = [
            'wildberries.ru',
            'ozon.ru',
            'lamoda.ru',
            'market.yandex.ru',
        ]
        domain = parsed.netloc.lower().replace('www.', '')
        if not any(domain.endswith(d) for d in allowed_domains):
            raise ValidationError(
                "Ссылки принимаются только с маркетплейсов: "
                f"{', '.join(allowed_domains)}"
            )
        return NormalizedInput(kind="url", url=raw)

    raise ValidationError(
        "Входные данные должны быть либо байтами изображения, "
        "либо строкой-ссылкой."
    )
