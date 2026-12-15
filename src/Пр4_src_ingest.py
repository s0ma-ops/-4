#src/ingest.py
def normalize_input(raw):
     if not isinstance(raw, (bytes, str)):
        raise ValueError("Ожидается bytes (фото) или str (ссылка)")
    
     if isinstance(raw, bytes):
        if len(raw) > 5 * 1024 * 1024:
            raise ValueError("Изображение больше 5 МБ")
        return {"kind": "image", "data": raw, "url": None}
    
     if not raw.startswith(("http://", "https://")):
        raise ValueError("Ссылка должна начинаться с http:// или https://")
    return {"kind": "url", "data": None, "url": raw}
