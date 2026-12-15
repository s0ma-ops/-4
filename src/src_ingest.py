# src/ingest.py
<<<<<<< Updated upstream

def normalize_input(raw):
    """
    Приводит фото (bytes) или ссылку (str) к словарю.

    Фото -> {"kind": "image", "data": ..., "url": None}.
    Ссылка -> {"kind": "url", "data": None, "url": ...}.

    При неверном типе, битом URL или файле больше 5 МБ поднимает ValueError.
    """
=======
def normalize_input(raw):
>>>>>>> Stashed changes
    if not isinstance(raw, (bytes, str)):
        raise ValueError("Ожидается bytes (фото) или str (ссылка)")
    
    if isinstance(raw, bytes):
        if len(raw) > 5 * 1024 * 1024:
            raise ValueError("Изображение больше 5 МБ")
        return {"kind": "image", "data": raw, "url": None}
<<<<<<< Updated upstream

    # Обработка строки как ссылки
=======
    
>>>>>>> Stashed changes
    if not raw.startswith(("http://", "https://")):
        raise ValueError("Ссылка должна начинаться с http:// или https://")
    
    return {"kind": "url", "data": None, "url": raw}
