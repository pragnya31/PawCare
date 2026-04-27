from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from utils.role_required import role_required

from services.medical_service import (
    add_medical_record,
    get_medical_records
)

medical_bp = Blueprint(
    "medical_bp",
    __name__
)


# ==============================
# ➕ ADD MEDICAL RECORD (OWNER)
# ==============================

@medical_bp.route("/add", methods=["POST"])
@jwt_required()
def add_medical_route():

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

    if not data.get("diagnosis"):
        return jsonify({
            "error": "diagnosis required"
        }), 400

    data["owner_id"] = user_id

    result = add_medical_record(data)

    return jsonify(result)


# ==============================
# 📄 GET MEDICAL RECORDS
# ==============================

@medical_bp.route("/get/<pet_id>", methods=["GET"])
@jwt_required()
def get_medical_route(pet_id):

    result = get_medical_records(pet_id)

    return jsonify(result)


# ==============================
# 🧑‍⚕️ ADD MEDICAL RECORD (VET)
# ==============================

@medical_bp.route("/vet/add", methods=["POST"])
@jwt_required()
@role_required("vet")
def add_medical_record_vet():

    data = request.json

    if not data:
        return jsonify({
            "error": "Request body missing"
        }), 400

    if not data.get("pet_id"):
        return jsonify({
            "error": "pet_id required"
        }), 400

    if not data.get("diagnosis"):
        return jsonify({
            "error": "diagnosis required"
        }), 400

    result = add_medical_record(data)

    return jsonify(result)