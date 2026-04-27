from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from diet.diet_engine import (
    check_food_safety,
    get_disease_diet,
    get_food_guide
)

diet_bp = Blueprint(
    "diet",
    __name__
)


# ==============================
# 🍖 FOOD CHECK API
# ==============================

@diet_bp.route("/check-food", methods=["POST"])
def check_food():

    data = request.json

    animal = data.get("animal")
    food = data.get("food")
    disease = data.get("condition")

    # Food safety check
    food_result = check_food_safety(
        animal,
        food
    )

    # Disease diet check
    diet_result = get_disease_diet(
        disease
    )

    return jsonify({

        "food_check":
        food_result,

        "diet":
        diet_result

    })



# ==============================
# 🥗 DISEASE DIET API
# ==============================

@diet_bp.route(
"/disease-diet",
methods=["POST"]
)
def disease_diet():

    data = request.json

    disease = data.get("disease")

    if not disease:

        return jsonify({
            "error":
            "disease required"
        }), 400

    result = get_disease_diet(
        disease
    )

    return jsonify(result)


# ==============================
# 🐾 FOOD GUIDE API
# ==============================

@diet_bp.route(
"/food_guide/<animal>",
methods=["GET"]
)
@jwt_required()
def food_guide_route(animal):

    result = get_food_guide(
        animal
    )

    return jsonify(result)