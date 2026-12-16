# src/ingest.py
from dataclasses import dataclass


class ValidationError(Exception):
    pass

@dataclass
class NormalizedInput:
    kind: str  
    data: bytes = None 
    url: str = ""    
def normalize_input(raw: bytes | str) -> NormalizedInput:    
    MAX_SIZE = 5 * 1024 * 1024
    
    if isinstance(raw, bytes):
        if len(raw) > MAX_SIZE:
            raise ValidationError("Фото превышает лимит 5 МБ")
        return NormalizedInput(kind="image", data=raw)
    
    if isinstance(raw, str):
        raw = raw.strip()
        if not raw:
            raise ValidationError("Ссылка пустая")
        if not raw.startswith(("http://", "https://")):
            raise ValidationError("Ссылка должна начинаться с http:// или https://")
        return NormalizedInput(kind="url", url=raw)
    
    raise ValidationError("Вход должен быть bytes (фото) или str (ссылка)")
