from flask import Flask
from flask_cors import CORS

from extensions import db
from routes.patient_routes import patient_bp

from routes.export_routes import export_bp

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///health.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    CORS(app)

    db.init_app(app)

    with app.app_context():
        from models.patient import Patient
        db.create_all()

    app.register_blueprint(patient_bp, url_prefix="/api")
    app.register_blueprint(export_bp, url_prefix="/api")
    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)