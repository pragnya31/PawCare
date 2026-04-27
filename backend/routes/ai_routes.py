from flask import Blueprint, request, jsonify

# 🧠 ML Predictor
from ml.predictor import predict_disease

# 🥗 Diet System
from diet.diet_engine import (
    get_disease_diet,
    check_food_safety
)

# 🚨 Emergency System
from diet.emergency_engine import check_emergency


# -----------------------
# MEMORY (chat sessions)
# -----------------------
chat_sessions = {}

ai_bp = Blueprint("ai", __name__)


# ==========================================
# START CHAT
# ==========================================
@ai_bp.route("/chat/start", methods=["POST"])
def chat_start():

    user_id = request.json.get("user_id", "default")

    chat_sessions[user_id] = {
        "step": 1,
        "animal": None,
        "symptoms": [],
        "disease": None
    }

    return jsonify({
        "message": "What animal is your pet? (dog / cat / etc)"
    })


# ==========================================
# CHAT FLOW
# ==========================================
@ai_bp.route("/chat/message", methods=["POST"])
def chat_message():

    user_id = request.json.get("user_id", "default")
    message = request.json.get("message", "").lower()

    session = chat_sessions.get(user_id)

    if not session:
        return jsonify({
            "message": "Start chat first using /chat/start"
        }), 400

    # -----------------
    # STEP 1: animal
    # -----------------
    if session["step"] == 1:

        session["animal"] = message
        session["step"] = 2

        return jsonify({
            "message": "List symptoms separated by commas"
        })


    # -----------------
    # STEP 2: symptoms + ML + Emergency
    # -----------------
    if session["step"] == 2:

        symptoms = [s.strip() for s in message.split(",")]

        session["symptoms"] = symptoms
        session["step"] = 3

        # 🧠 ML Prediction
        result = predict_disease(
            symptoms=symptoms,
            animal=session["animal"]
        )

        if result:

            session["disease"] = result[0]["disease"]

            # 🚨 EMERGENCY CHECK
            emergency = check_emergency(
                session["disease"],
                symptoms
            )

        else:

            session["disease"] = "unknown"

            emergency = {
                "status": "UNKNOWN",
                "message": "Disease not detected"
            }

        return jsonify({
            "message":
                f"Possible disease: {session['disease']}",

            "emergency_status":
                emergency["status"],

            "emergency_message":
                emergency["message"]
        })


    # -----------------
    # STEP 3: DIET
    # -----------------
    if session["step"] == 3:

        diet = get_disease_diet(
            session["disease"]
        )

        session["step"] = 4

        return jsonify({
            "message": "Diet recommendation ready",

            "disease":
                session["disease"],

            "recommended":
                diet.get("recommended", []),

            "avoid":
                diet.get("avoid", [])
        })


    # -----------------
    # STEP 4: END
    # -----------------
    return jsonify({
        "message":
            "Chat completed. Restart required."
    })


# ==========================================
# FOOD SAFETY CHECK
# ==========================================
@ai_bp.route("/check-food", methods=["POST"])
def check_food():

    try:

        data = request.json

        animal = data.get("animal")
        food = data.get("food")

        result = check_food_safety(
            animal,
            food
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


# ==========================================
# DISEASE DIET ONLY
# ==========================================
@ai_bp.route("/disease-diet", methods=["POST"])
def disease_diet():

    try:

        disease = request.json.get("disease")

        diet = get_disease_diet(
            disease
        )

        return jsonify(diet)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500