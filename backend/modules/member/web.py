from flask import Blueprint, render_template, request
from modules.member.model import Member
from extensions import db

bp = Blueprint(
    "member_web",
    __name__,
    url_prefix="/members"
)


@bp.get("/")
def member_list():
    """
    會員查詢頁
    /members/?name=王?同
    """
    name = request.args.get("name", "")
    q = Member.query

    if name:
        pattern = name.replace("?", "_")
        q = q.filter(Member.name.like(f"%{pattern}%"))

    members = q.limit(100).all()

    return render_template(
        "member/list.html",
        name=name,
        members=members
    )


@bp.get("/<int:church_id>")
def member_detail(church_id):
    """
    會員詳細頁
    """
    m = Member.query.filter(Member.church_id == church_id).first_or_404()

    return render_template(
        "member/detail.html",
        member=m
    )
