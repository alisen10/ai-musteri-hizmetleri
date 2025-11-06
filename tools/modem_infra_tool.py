from repositories.isp_manager_repository import (
    get_modem_by_userid,
    get_infrastructure_events_by_userid,
    get_infrastructure_coverage,
    get_user_by_userid
)
from services.llm_service import call_llm
from services.vectordb_service import get_document_chunks
from repositories.connections import get_modemdb_connection

def parse_address(address: str):
    if not address:
        return None, None
    parts = [p.strip() for p in address.split(",")]
    if len(parts) == 2:
        district, city = parts[0], parts[1]
        return city, district
    return None, None

def get_modem_infra_response(user_id: int, question: str) -> str:
    # 1. Vector DB'den kullanıcı mesajına anlamca en yakın chunkları al
    context_from_docs = get_document_chunks(get_modemdb_connection(),question)

    # 2. Relational DB'den kullanıcı ve modem bilgisi al
    user = get_user_by_userid(user_id)
    if not user:
        return "Kullanıcı bilgisi bulunamadı."
    
    modem = get_modem_by_userid(user_id)
    if not modem:
        return "Modem bilgisi bulunamadı."
    
    events = get_infrastructure_events_by_userid(user_id)
    event_text = "Olay kaydı yok."
    if events:
        event_text = "\n".join(
            f"- {e[3]} ({e[6]}), şiddet: {e[7]}, çözüm durumu: {'Çözüldü' if e[8] else 'Devam ediyor'}"
            for e in events
        )

    city, district = parse_address(user["address"])
    coverage_text = "Kapsama bilgisi bulunamadı."
    if city and district:
        coverage = get_infrastructure_coverage(city, district)
        if coverage:
            coverage_text = "\n".join(
                f"- {c[3]}: {'Var' if c[4] else 'Yok'} (Güncelleme: {c[5]})"
                for c in coverage
            )

    # 3. Sistem promptu 
    system_info = f"""
    Kullanıcının sorusuna kısa ve açık bir cevap ver.
    Sen bir internet servis sağlayıcısının teknik destek temsilcisisin.
    Kullanıcının modem ve altyapı ile alakalı sorularına kısa ve açıklayıcı cevaplar vereceksin.
    Müşterinin adı: {user['name']}
    Adresi: {user['address']}

    --- Modem bilgileri ---
    Durum: {modem['status']}
    Son yeniden başlatma: {modem['last_restarted']}
    Çalışma süresi: {modem['uptime_days']} gün
    Son kontrol: {modem['last_checked']}
    Bağlantı tipi: {modem['connection_type']}
    SNR Margin: {modem['snr_margin']}
    Hat Zayıflaması: {modem['line_attenuation']}
    Son sorun: {modem['last_issue']}
    Bakım modu: {modem['maintenance_flag']}
    Uyarı seviyesi: {modem['alert_level']}

    --- Altyapı olayları ---
    {event_text}

    --- Kapsama bilgisi ---
    {coverage_text}

    {context_from_docs}
    """
    # 4. LLM çağrısı
    messages = [
        {"role": "system", "content": system_info},
        {"role": "user", "content": question}
    ]
    try:
        llm_response = call_llm(messages=messages, model="meta-llama-3.1-8b-instruct", temperature=0.6)
        return llm_response.strip()
    except Exception as e:
        return f"LLM çağrısı sırasında hata oluştu: {e}"