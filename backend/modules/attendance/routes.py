from flask import Blueprint, jsonify
from modules.member.model import Member

bp = Blueprint(
    "attendance",
    __name__,
    url_prefix="/api/attendance"
)


@bp.get("/ping")
def ping():
    return jsonify({
        "module": "attendance",
        "status": "ok"
    })


@bp.get("/by-member/<int:church_id>")
def by_member(church_id):
    m = Member.query.filter_by(church_id=church_id).first_or_404()

    return jsonify({
        "church_id": m.church_id,
        "name": m.name,
        "section": m.section,
        "att_y": m.att_y,
        "att_12m": m.att_12m,
        "att_str": getattr(m, "att_str", None),
    })


@bp.get("/stat/<int:church_id>")
def stat(church_id):
    m = Member.query.filter_by(church_id=church_id).first_or_404()

    def parse_att(s):
        if not s:
            return []
        return [int(x) for x in s.split("-") if x.isdigit()]

    att_y_list = parse_att(m.att_y)
    att_12m_list = parse_att(m.att_12m)

    return jsonify({
        "church_id": m.church_id,
        "name": m.name,
        "att_y_list": att_y_list,
        "att_12m_list": att_12m_list,
        "att_y_total": sum(att_y_list),
        "att_12m_total": sum(att_12m_list),
    })


@bp.get("/latest")
def latest():
    members = (
        Member.query
        .filter(Member.att_update.isnot(None))
        .order_by(Member.att_update.desc())
        .limit(20)
        .all()
    )

    return jsonify([
        {
            "church_id": m.church_id,
            "name": m.name,
            "section": m.section,
            "att_update": m.att_update.isoformat() if m.att_update else None,
            "att_12m": m.att_12m,
        }
        for m in members
    ])
