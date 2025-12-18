from flask import Flask, jsonify
from backend.config import Config
from backend.extensions import db, migrate, jwt
from backend.modules import load_modules


def create_app():
    print(">>> create_app() called <<<")

    app = Flask(__name__)
    app.config.from_object(Config)

    # =========================
    # 初始化 extensions（關鍵）
    # =========================
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # =========================
    # health check
    # =========================
    @app.route("/ping")
    def ping():
        return jsonify({
            "service": "nads25-backend",
            "status": "ok"
        })

    # =========================
    # 載入模組（Blueprint）
    # ⚠️ 一定要在 init_app 之後
    # =========================
    print(">>> loading modules <<<")
    load_modules(app)

    return app
