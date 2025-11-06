from services.chat_service import add_message_to_history, get_history
from repositories.isp_manager_repository import (
    get_user_by_userid,
    get_internet_packages,
    get_user_package_usage_by_userid
)
from services.llm_service import call_llm
from services.vectordb_service import get_document_chunks
from repositories.connections import get_supportdb_connection

def get_supporter_response(user_id: int, question: str) -> str:
    context_from_docs = get_document_chunks(get_supportdb_connection(),question)
    # --- Kullanıcı bilgisi ---
    user = get_user_by_userid(user_id)
    if not user:
        return "Kullanıcı bilgisi bulunamadı."
    name = user["name"]
    address = user["address"]

    # --- Kullanıcının paket kullanımı ---
    package_usage = get_user_package_usage_by_userid(user_id)
    if package_usage:
        usage_text = f"""
        Paket ID: {package_usage['package_id']}
        Modem ID: {package_usage['modem_id']}
        Ay: {package_usage['month']}
        Toplam Kota: {package_usage['total_quota']} GB
        Kalan Kota: {package_usage['remaining_quota']} GB
        Son Güncelleme: {package_usage['last_updated']}
        """
    else:
        usage_text = "Kullanıcının paket kullanım bilgisi bulunamadı."

    # --- İnternet paketleri ---
    internet_packages = get_internet_packages()
    if internet_packages:
        packages_text = "\n".join([f"{p[1]} - {p[2]}/{p[3]} Mbps - {p[4]} TL" for p in internet_packages])
    else:
        packages_text = "Sisteminde internet paketi bulunamadı."

    # --- LLM için sistem bilgisi ---
    system_info = f"""
    Kullanıcı eğer sana internet konusundan farklı bir şey sorarsa cevap verme.
    Bu durumda "Bu konuda size yardımcı olamam." cevabını ver.
    Sen bir internet servis sağlayıcısının müşteri hizmetleri temsilcisisin.
    Kullanıcının sorusuna kısa ve net cevap ver.
    Müşteri bilgileri:
    Adı: {name}
    Adres: {address}

    Kullanıcının paket bilgileri:
    {usage_text}

    Mevcut internet paketleri:
    {packages_text}

    Kullanıcıya cevap verirken yararlanabileceğin kaynak:
    {context_from_docs}
    """

    # Chat mesajları
    history = get_history(user_id)
    messages = [{"role": "system", "content": system_info}] + history + [{"role": "user", "content": question}]

    # Ortak LLM çağrısı
    suggestion = call_llm(messages, temperature=0.7)

    # Mesajları kaydet
    add_message_to_history(user_id, "user", question)
    add_message_to_history(user_id, "assistant", suggestion)

    return suggestion
