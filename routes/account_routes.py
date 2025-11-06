from flask import Blueprint, render_template, request, session, jsonify, redirect, url_for
from agents.agent import run_agent
from services.response_service import format_llm_response

account_bp = Blueprint("account", __name__, url_prefix="/account")

@account_bp.route("/chat")
def account_chat():
    if "user_id" not in session:
        return redirect(url_for("auth.account_login"))
    return render_template("account_chat.html", full_name=session.get("full_name"))

@account_bp.route('/get_suggestion', methods=['POST'])
def api_get_suggestion():
    if "user_id" not in session:
        return jsonify({"error": "Oturum bulunamadı"}), 401
    
    data = request.json
    question = data.get("question", "").strip()
    if not question:
        return jsonify({"error": "question zorunludur"}), 400
    
    user_id = session["user_id"]
    suggestion = run_agent(user_id, question)
    formatted_response = format_llm_response(suggestion)
    return jsonify({"response": formatted_response})



from repositories.isp_manager_repository import (
    get_user_by_userid,
    get_modem_by_userid,
    get_user_package_usage_by_userid,
    get_internet_package_by_user,
    get_infrastructure_events_by_userid,
    get_infrastructure_coverage
)

@account_bp.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("auth.account_login"))

    user_id = session["user_id"]

    # 1. Kullanıcı bilgileri
    user = get_user_by_userid(user_id)

    # 2. Modem bilgileri
    modem = get_modem_by_userid(user_id)

    # 3. Kullanıcının paket kullanımı
    usage = get_user_package_usage_by_userid(user_id)

    # 4. Paket detayları (paket_id modem veya usage’dan alınır)
    package = None
    if modem and "package_id" in usage:
        package = get_internet_package_by_user(user_id)

    return render_template(
        "profile.html",
        user=user,
        user_id=user["user_id"],
        modem=modem,
        usage=usage,
        package=package,
        
    )
