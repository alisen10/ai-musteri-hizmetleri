from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from repositories.isp_manager_repository import get_user_by_userid

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/login", methods=["GET"])
def id_login():
    return render_template("account_login.html")

@auth_bp.route("/login", methods=["POST"])
def login():
    user_id = request.form.get("user_id")
    if not user_id:
        return "Kullanıcı ID boş olamaz", 400

    user = get_user_by_userid(user_id)
    if not user:
        flash("Kullanıcı Numarası Hatalı!", "error")
        return redirect(url_for('auth.user_login'))

    # Sadece verification code ve geçici user_id sakla
    session["temp_user_id"] = user_id
    
    # Demo doğrulama kodu
    DEMO_VERIFICATION_CODE = "1234"
    session["verification_code"] = DEMO_VERIFICATION_CODE

    return redirect(url_for("auth.verify_code"))

@auth_bp.route("/user_login", methods=["GET"])
def user_login():
    return render_template("user_login.html")

@auth_bp.route("/verify_code", methods=["GET", "POST"])
def verify_code():
    if request.method == "POST":
        code = request.form.get("code")
        if code == session.get("verification_code"):
            # temp_user_id üzerinden user bilgilerini al
            user_id = session.get("temp_user_id")
            user = get_user_by_userid(user_id)

            # Asıl session bilgilerini oluştur
            session.clear()
            session["user_id"] = user_id
            session["full_name"] = user["name"]

            flash("Giriş başarılı!")
            return redirect(url_for("account.account_chat"))
        else:
            flash("Geçersiz doğrulama kodu")
            return redirect(url_for("auth.verify_code"))
    return render_template("verify_code.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

