import re

def format_llm_response(raw_text: str) -> str:
    """
    LLM cevabını okunabilir hale getirir:
    - Numara ile başlayan maddeleri alt satıra geçirir
    - Fazla boşlukları temizler
    - Yıldızları tamamen siler
    """
    # 1. Tüm yıldızları sil ve çevresindeki boşlukları temizle
    text_no_stars = re.sub(r"\*+", "", raw_text).strip()

    # 2. Numara ile başlayan maddeleri alt satıra geçir
    #    Örnek: "1. Madde" veya "1) Madde" veya "1 - Madde"
    text_with_newlines = re.sub(r"(\s|^)(\d+)([.)-])\s+", r"\n\2\3 ", text_no_stars)

    # 3. Fazla boşlukları temizle (iki veya daha fazla satır boşluğu -> iki satır boşluk)
    formatted = re.sub(r"\n{2,}", "\n\n", text_with_newlines)

    # 4. Satır başı ve sonu boşluklarını temizle
    formatted = "\n".join([line.strip() for line in formatted.splitlines() if line.strip()])

    return formatted
