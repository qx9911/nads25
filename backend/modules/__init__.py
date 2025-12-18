import importlib
import pkgutil
import modules

def load_modules(app):
    from modules.member.module import init_app as member_init
    from modules.attendance.module import init_app as attendance_init
    from modules.user.module import init_app as user_init
    from modules.auth.module import init_app as auth_init

    print("[MODULE] loading: member")
    member_init(app)
    print("[MODULE] registered: member")

    print("[MODULE] loading: attendance")
    attendance_init(app)
    print("[MODULE] registered: attendance")

    print("[MODULE] loading: user")
    user_init(app)
    print("[MODULE] registered: user")

    print("[MODULE] loading: auth")
    auth_init(app)
    print("[MODULE] registered: auth")
