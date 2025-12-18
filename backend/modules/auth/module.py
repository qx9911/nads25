from .routes import auth_bp


def init_app(app):
    print(">>> auth.init_app() called <<<")
    app.register_blueprint(auth_bp)
