from flask import Blueprint, jsonify, request

# Blueprint 一定要叫 bp（配合 module.py 的 import）
bp = Blueprint(
    "member",
    __name__,
    url_prefix="/api/member"
)

@bp.route("/", methods=["GET"])
def member_index():
    """
    測試用 API
    GET /api/member/
    """
    return jsonify({
        "module": "member",
        "status": "ok"
    })


@bp.route("/ping", methods=["GET"])
def member_ping():
    """
    健康檢查
    GET /api/member/ping
    """
    return jsonify({
        "service": "member",
        "ping": "pong"
    })


@bp.route("/echo", methods=["POST"])
def member_echo():
    """
    測試 POST JSON
    POST /api/member/echo
    """
    data = request.get_json(silent=True) or {}
    return jsonify({
        "received": data
    })
