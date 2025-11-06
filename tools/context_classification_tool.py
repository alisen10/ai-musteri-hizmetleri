from services.llm_service import call_llm 

def classify_context_tool(user_message: str) -> str:

    system_info = """
    Sen bir sınıflandırma asistanısın. Görevin sadece kullanıcı mesajını incelemek ve
    aşağıdaki dört kategoriden uygun olanını seçip **tek kelime** olarak döndürmektir:

    - paket: internet paketleri ve kota talepleri
    - modem: modem ile ilgili işlemler veya sorunlar
    - altyapı: altyapı ve bağlantı tipi sorguları
    - fatura: fatura ve ödeme ile ilgili sorular

    Kurallar:
    - Cevabın sadece bu dört kelimeden biri olacak: paket, modem, altyapı, fatura.
    - Başka hiçbir şey döndürme. Cümle kurma, açıklama yazma, başka kelime üretme.
    - Emin olamazsan "bilmiyorum" yaz.

    Örnekler
    Kullanıcı:"VDSL 50 mbps ile değiştir" → Cevap: paket 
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
        return "Bilmiyorum"
    
