from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from utils.role_required import role_required

from services.vaccination_service import (
    add_vaccination,
    get_vaccinations
)

vaccination_bp = Blueprint(
    "vaccination_bp",
    __name__
)


# ==============================
# ➕ ADD VACCINATION (OWNER)
# ==============================

@vaccination_bp.route("/add", methods=["POST"])
@jwt_required()
def add_vaccination_route():

    user_id = get_jwt_identity()

    data = request.json

    if not data:
        return jsonify({
            "error": "Request body missing"
        }), 400

    if not data.get("pet_id"):
        return jsonify({
            "error": "pet_id required"
        }), 400

    if not data.get("vaccine_name"):
        return jsonify({
            "error": "vaccine_name required"
        }), 400

    data["owner_id"] = user_id

    result = add_vaccination(data)

    return jsonify(result)


# ==============================
# 📄 GET VACCINATIONS
# ==============================

@vaccination_bp.route("/get/<pet_id>", methods=["GET"])
@jwt_required()
def get_vaccination_route(pet_id):

    result = get_vaccinations(pet_id)

    return jsonify(result)


# ==============================
# 🧑‍⚕️ ADD VACCINATION (VET)
# ==============================

@vaccination_bp.route("/vet/add", methods=["POST"])
@jwt_required()
@role_required("vet")
def add_vaccination_vet():

    data = request.json

    if not data:
        return jsonify({
            "error": "Request body missing"
        }), 400

    if not data.get("pet_id"):
        return jsonify({
            "error": "pet_id required"
        }), 400

    if not data.get("vaccine_name"):
        return jsonify({
            "error": "vaccine_name required"
        }), 400

    result = add_vaccination(data)

    return jsonify(result)