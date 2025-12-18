from flask import Blueprint, jsonify
from modules.user.model import User
#from models.user import User
#from .model import User

bp = Blueprint(
    "user",
    __name__,
    url_prefix="/api/user"
)

@bp.get("/ping")
def ping():
    return jsonify({"module": "user", "status": "ok"})
