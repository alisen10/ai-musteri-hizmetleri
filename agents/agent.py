from tools.package_invoice_tool import get_package_invoice_response
from tools.supporter_tool import get_supporter_response
from tools.user_intent_tool import get_intent_tool
from tools.context_classification_tool import classify_context_tool
from tools.package_selection_tool import select_requested_package_tool
from tools.modem_infra_tool import get_modem_infra_response
from repositories.isp_manager_repository import update_user_package, get_internet_packages, restart_modem

def run_agent(user_id: int, question: str) -> str:
    # 1. Context ve operation belirle
    context_word = classify_context_tool(question)
    intent = get_intent_tool(question)

    # 2. Workflow mantığı
    if context_word.lower() in ["paket", "fatura"]:
        if intent == "bilgi":
            return get_package_invoice_response(user_id, question)
        elif intent == "işlem":
            packages = get_internet_packages()
            requested_package_name = select_requested_package_tool(question, packages)
            package = next((p for p in packages if p[1].lower() == requested_package_name.lower()), None)
            if package:
                success = update_user_package(user_id, package[0])
                return f"Paketiniz başarıyla {package[1]} olarak değiştirildi ✅" if success else "Paket değiştirilemedi, lütfen tekrar deneyin."
            else:
                return f"Belirttiğiniz paket sistemde bulunamadı: {requested_package_name}"
    
    elif context_word.lower() in ["altyapı", "modem"]:
        if intent == "bilgi":
            return get_modem_infra_response(user_id, question)
        elif intent == "işlem":
            restart_modem(user_id)
            return "Modeminiz başarıyla yeniden başlatıldı ✅"

    return get_supporter_response(user_id, question)
