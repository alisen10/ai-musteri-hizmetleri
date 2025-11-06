from flask import Blueprint, render_template, request, jsonify
from tools.general_suggestion_tool import general_suggestion_tool
from services.response_service import format_llm_response

guest_bp = Blueprint("guest", __name__, url_prefix="/guest")

@guest_bp.route("/chat")
def guest_chat():
    return render_template("guest_chat.html")

@guest_bp.route('/get_suggestion_for_guest_users', methods=['POST'])
def api_get_suggestion_for_guest_users():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "Geçersiz JSON verisi"}), 400

        question = data.get("question", "").strip()
        if not question:
            return jsonify({"error": "question zorunludur"}), 400

        suggestion = general_suggestion_tool(question)

        formatted_answer = format_llm_response(suggestion)
        return jsonify({"response": formatted_answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
