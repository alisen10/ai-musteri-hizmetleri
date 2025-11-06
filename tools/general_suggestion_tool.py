from services.llm_service import call_llm
from services.vectordb_service import get_document_chunks
from repositories.connections import get_generaldb_connection

def general_suggestion_tool(question: str) -> str:
    
    # Kullanıcı mesajına cevap vermek için anlamca yakın olan chunklar vector DB'den çekiliyor
    context_from_docs = get_document_chunks(get_generaldb_connection(),question)

    # Sistem promptu
    system_info = f"""
    Sen bir İnternet Servis Sağlayıcı şirketinde müşteri hizmetleri temsilcisisin.
    Sorulara Türkçe cevap vereceksin ve aşağıdaki bağlamda bulunan bilgilerin dışında bir bilgi verme.
    Kullanıcı eğer sana internet konusundan farklı bir şey sorarsa cevap verme.
    Bu durumda "Bu konuda size yardımcı olamam." cevabını ver.
    
    {context_from_docs}
    """

    # Messages yapısı oluştur
    messages = [
        {"role": "system", "content": system_info},
        {"role": "user", "content": question}
    ]

    # LLM çağrısı
    try:
        llm_response = call_llm(messages=messages, model="meta-llama-3.1-8b-instruct", temperature=0.7)
        return llm_response.strip()
    except Exception as e:
        print("LLM çağrısı sırasında hata:", e)
        return "Bu konuda size yardımcı olamam."