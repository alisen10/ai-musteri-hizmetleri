from services.llm_service import call_llm

def get_intent_tool(user_message: str) -> str:
    """
    Kullanıcının mesajını analiz ederek amacını belirler.
    Dönen değer: 'bilgi' veya 'işlem'
    """
    system_info = """
    Aşağıdaki kullanıcı mesajını incele ve amacını belirle.

        Kurallar:
        - Eğer kullanıcı sadece bir bilgi istiyorsa "bilgi" yaz.
        - Eğer kullanıcı bir işlem yapılmasını istiyorsa "işlem" yaz.
        - Başka hiçbir şey yazma. Noktalama işareti, açıklama veya cümle yok. 
        - Sadece tek kelime döndür.

        Örnekler:
        Kullanıcı: "Yaşadığım yerde altyapı türü nedir?" → Cevap: bilgi
        Kullanıcı: "Modemimi yeniden başlat." → Cevap: işlem
        Kullanıcı: "Fatura tutarım ne kadar?" → Cevap: bilgi
        Kullanıcı: "Paketimi değiştir." → Cevap: işlem
        Kullanıcı: "SNR margin değerim kaç?" → Cevap: bilgi
        Kullanıcı: "Bakım modunu aç." → Cevap: işlem
        Kullanıcı: "İnternetim neden yavaş?" → Cevap: bilgi
        Kullanıcı: "Modem hangi durumlarda yeniden başlatılmalı" → Cevap: bilgi 
        Kullanıcı: "Modemi nasıl yeniden başlatabilirim" → Cevap: bilgi
        Kullanıcı: "İnternet paketi hakkında bilgi ver" → Cevap: bilgi

    """
    messages = [
        {"role": "system", "content": system_info},
        {"role": "user", "content": user_message}
    ]

    try:
        llm_response = call_llm(messages=messages, model="meta-llama-3.1-8b-instruct", temperature=0.7)
        return llm_response.strip().lower()
    except Exception as e:
        print("LLM çağrısı sırasında hata:", e)
        return "bilgi"  