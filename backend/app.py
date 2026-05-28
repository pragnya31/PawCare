from flask import Flask, request, jsonify
from flask_cors import CORS
from extensions import jwt
import os
from dotenv import load_dotenv

# ML Import
from ml.predictor import predict_disease

# Import Blueprints
from routes.user_routes import user_bp
from routes.pet_routes import pet_bp
from routes.appointment_routes import appointment_bp
from routes.medical_routes import medical_bp
from routes.vaccination_routes import vaccination_bp
from routes.billing_routes import billing_bp
from routes.ai_routes import ai_bp
from routes.diet_routes import diet_bp
from routes.notification_routes import notification_bp
# Load environment variables
load_dotenv()


def create_app():

    app = Flask(__name__)

    # 🔐 JWT Configuration
    app.config["JWT_SECRET_KEY"] = os.getenv(
        "JWT_SECRET_KEY",
        "super-secret-key"
    )

    # 🌐 Enable CORS
    CORS(app)

    # Initialize JWT
    jwt.init_app(app)

    # 📦 Register Blueprints

    app.register_blueprint(
        user_bp,
        url_prefix="/api/users"
    )

    app.register_blueprint(
        pet_bp,
        url_prefix="/api/pets"
    )

    app.register_blueprint(
        appointment_bp,
        url_prefix="/api/appointments"
    )

    app.register_blueprint(
        medical_bp,
        url_prefix="/api/medical"
    )

    app.register_blueprint(
        vaccination_bp,
        url_prefix="/api/vaccinations"
    )

    app.register_blueprint(
        billing_bp,
        url_prefix="/api/billing"
    )

    app.register_blueprint(
        ai_bp,
        url_prefix="/api/ai"
    )

    app.register_blueprint(
        diet_bp,
        url_prefix="/api/diet"
    )

    app.register_blueprint(
    notification_bp,
    url_prefix="/api/notifications"
    )

    # 🏠 Home Route
    @app.route("/")
    def home():
        return {
            "message": "PawCare MongoDB API Running",
            "status": "OK"
        }

    # ❤️ Health Check
    @app.route("/health")
    def health_check():
        return {
            "status": "Healthy",
            "service": "PawCare Backend"
        }

    # 🧠 ML Prediction Route
    @app.route("/predict", methods=["POST"])
    def predict():

        try:
            data = request.json

            animal = data.get("animal")
            symptoms = data.get("symptoms")

            # Validate input
            if not animal or not symptoms:
                return jsonify({
                    "error": "Animal and symptoms are required"
                }), 400

            # Call ML model
            result = predict_disease(
                symptoms=symptoms,
                animal=animal
            )

            return jsonify({
                "predictions": result
            })

        except Exception as e:

            return jsonify({
                "error": str(e)
            }), 500

    return app


# Create App Instance
app = create_app()


# 🚀 Run Server
if __name__ == "__main__":

    app.run(
        debug=False,
        use_reloader=False,
        host="0.0.0.0",
        port=5000
    )