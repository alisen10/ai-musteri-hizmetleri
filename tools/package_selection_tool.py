from services.llm_service import call_llm

def select_requested_package_tool(user_message: str, available_packages: list[tuple]) -> str:
    
    package_list_text = "\n".join([f"{p[1]}" for p in available_packages])
    system_info = f"""
    Kullanıcı bir internet paketi seçmek istiyor.
    Aşağıdaki paketler mevcuttur (tam olarak yazıldığı gibi):
    {package_list_text}

    Görev: Kullanıcının mesajında geçen **tam paket adını** döndür. 
    Eğer mesajdaki paket adı listede yoksa, **hiçbir tahmin yapma**.
    Sadece ve sadece listede bulunan paketi döndür.
    Başka hiçbir yorum, ek bilgi veya alternatif yazma.
    """

    messages = [
        {"role": "system", "content": system_info},
        {"role": "user", "content": user_message}
    ]

    result = call_llm(messages)

    # Boş veya None dönerse, default olarak boş string
    return result.strip() if result else ""