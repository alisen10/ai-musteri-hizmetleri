from services.chat_service import add_message_to_history, get_history
from services.llm_service import call_llm
from repositories.isp_manager_repository import (
    get_user_by_userid,
    get_internet_packages,
    get_user_package_usage_by_userid
)

def get_package_invoice_response(user_id: int, question: str) -> str:
    # Kullanıcı bilgisi
    user = get_user_by_userid(user_id)
    if not user:
        return "Kullanıcı bilgisi bulunamadı."
    name = user["name"]
    address = user["address"]

    # Kullanıcının paket kullanımı 
    package_usage = get_user_package_usage_by_userid(user_id)
    if package_usage:
        usage_text = f"""
        Ay: {package_usage['month']}
        Son Güncelleme: {package_usage['last_updated']}
        """
    else:
        usage_text = "Kullanıcının paket kullanım bilgisi bulunamadı."

    # İnternet paketleri
    internet_packages = get_internet_packages()
    if internet_packages:
        packages_text = "\n".join([f"{p[1]} - {p[2]}/{p[3]} Mbps - {p[4]} TL" for p in internet_packages])
    else:
        packages_text = "Sisteminde internet paketi bulunamadı."

    # LLM için sistem bilgisi
    system_info = f"""
    Sen bir internet servis sağlayıcısının müşteri hizmetleri temsilcisisin.
    Kullanıcı eğer sana internet konusundan farklı bir şey sorarsa cevap verme.
    Bu durumda "Bu konuda size yardımcı olamam." cevabını ver.

    Müşteri bilgileri:
    Adı: {name}
    Adres: {address}

    Kullanıcının mevcut kullandığı paket bilgileri:
    {usage_text}

    Mevcut internet paketleri:
    {packages_text}
    """

    # Chat mesajları
    history = get_history(user_id)
    messages = [{"role": "system", "content": system_info}] + history + [{"role": "user", "content": question}]

    suggestion = call_llm(messages)
    
    # Mesajları kaydet
    add_message_to_history(user_id, "user", question)
    add_message_to_history(user_id, "assistant", suggestion)

    return suggestion
