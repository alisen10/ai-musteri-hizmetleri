from flask import Flask, render_template
from routes.auth_routes import auth_bp
from routes.account_routes import account_bp
from routes.guest_routes import guest_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth_bp)
app.register_blueprint(account_bp)
app.register_blueprint(guest_bp)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
