from flask import Blueprint, request, jsonify, current_app
from datetime import datetime, timedelta
from sqlalchemy import text
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash, generate_password_hash
from backend.extensions import db
import secrets
import hashlib

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# =========================================================
# helpers（直接寫在這，避免 utils 來源不明）
# =========================================================
def generate_reset_token():
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


# =========================================================
# Login - 使用 username 登入
# =========================================================
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "username and password required"}), 400

    user = db.session.execute(
        text("""
            SELECT id, username, password_hash, role, is_active
            FROM users
            WHERE username = :username
        """),
        {"username": username},
    ).mappings().first()

    if not user or not user["is_active"]:
        return jsonify({"error": "invalid credentials"}), 401

    # ✅ 正確的 scrypt 驗證方式
    if not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "invalid credentials"}), 401

    access_token = create_access_token(
        identity=str(user["id"]),
        additional_claims={"role": user["role"]},
    )

    return jsonify({
        "access_token": access_token,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
        }
    }), 200


# =========================================================
# Forgot Password
# =========================================================
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    data = request.get_json(silent=True) or {}
    username = data.get("username")

    if not username:
        return jsonify({"message": "If account exists, email will be sent"}), 200

    user = db.session.execute(
        text("""
            SELECT id, email
            FROM users
            WHERE username = :username
              AND is_active = 1
        """),
        {"username": username},
    ).mappings().first()

    if not user:
        return jsonify({"message": "If account exists, email will be sent"}), 200

    raw_token = generate_reset_token()
    token_hash = hash_token(raw_token)
    expires_at = datetime.utcnow() + timedelta(minutes=30)

    db.session.execute(
        text("""
            INSERT INTO password_reset_tokens
            (user_id, token_hash, expires_at, used)
            VALUES (:user_id, :token_hash, :expires_at, 0)
        """),
        {
            "user_id": user["id"],
            "token_hash": token_hash,
            "expires_at": expires_at,
        },
    )
    db.session.commit()

    reset_url = (
        f"{current_app.config.get('FRONTEND_URL', 'http://localhost')}"
        f"/reset-password?token={raw_token}"
    )

    current_app.logger.warning(f"[PASSWORD RESET LINK] {reset_url}")

    return jsonify({"message": "If account exists, email will be sent"}), 200


# =========================================================
# Reset Password
# =========================================================
@auth_bp.route("/reset-password", methods=["POST"])
def reset_password():
    data = request.get_json(silent=True) or {}
    token = data.get("token")
    new_password = data.get("new_password")

    if not token or not new_password:
        return jsonify({"error": "token and new_password required"}), 400

    token_hash = hash_token(token)

    record = db.session.execute(
        text("""
            SELECT id, user_id, expires_at, used
            FROM password_reset_tokens
            WHERE token_hash = :token_hash
        """),
        {"token_hash": token_hash},
    ).mappings().first()

    if not record:
        return jsonify({"error": "invalid token"}), 400

    if record["used"]:
        return jsonify({"error": "token already used"}), 400

    if record["expires_at"] < datetime.utcnow():
        return jsonify({"error": "token expired"}), 400

    db.session.execute(
        text("""
            UPDATE users
            SET password_hash = :password_hash
            WHERE id = :user_id
        """),
        {
            "password_hash": generate_password_hash(new_password, method="scrypt"),
            "user_id": record["user_id"],
        },
    )

    db.session.execute(
        text("""
            UPDATE password_reset_tokens
            SET used = 1
            WHERE id = :id
        """),
        {"id": record["id"]},
    )

    db.session.commit()

    return jsonify({"message": "password reset successful"}), 200
