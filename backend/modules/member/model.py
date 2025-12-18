from extensions import db


class Member(db.Model):
    __tablename__ = "members"

    church_id = db.Column(db.BigInteger, primary_key=True)
    name = db.Column(db.String(255))
    section = db.Column(db.String(255))
    mobile1 = db.Column(db.String(50))
    email1 = db.Column(db.String(255))
    family_id = db.Column(db.BigInteger)
    baptized = db.Column(db.String(50))
    presence = db.Column(db.Integer)
    join_date = db.Column(db.Date)
    note = db.Column(db.Text)
    att_y = db.Column(db.String(255))
    att_12m = db.Column(db.String(50))
    att_str = db.Column(db.Text)
    att_update = db.Column(db.Date)
