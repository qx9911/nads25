import hashlib
import secrets
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


def generate_reset_token() -> str:
    """
    產生安全的一次性 reset token（寄給使用者）
    """
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """
    將 reset token 轉為 SHA256 雜湊後存入 DB
    """
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def hash_password(password: str) -> str:
    """
    產生密碼雜湊（使用 werkzeug，底層支援 scrypt / pbkdf2）
    """
    return generate_password_hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    """
    驗證使用者輸入密碼
    """
    return check_password_hash(password_hash, password)
