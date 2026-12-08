import os
from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-recomeco-fifo")

    from app.routes import bp
    app.register_blueprint(bp)
    return app


app = create_app()
