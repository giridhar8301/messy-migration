from flask import Flask, jsonify
from app.config.db import db, init_db

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    init_db(app)

    # Import blueprint here to avoid circular import
    from app.routes.users import user_bp
    app.register_blueprint(user_bp)

    @app.route("/")
    def health_check():
        return jsonify({"status": "OK", "message": "API is running"}), 200

    return app
