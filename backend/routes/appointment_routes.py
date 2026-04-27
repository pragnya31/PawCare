from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from utils.role_required import role_required

from services.appointment_service import (
    add_appointment,
    get_appointments,
    get_all_appointments_service,
    update_appointment_status
)

appointment_bp = Blueprint(
    "appointment_bp",
    __name__
)


# ==============================
# 🐾 ADD APPOINTMENT (OWNER)
# ==============================

@appointment_bp.route("/add", methods=["POST"])
@jwt_required()
def add_appointment_route():

    user_id = get_jwt_identity()

    data = request.json

    if not data:
        return jsonify({
            "error": "Request body missing"
        }), 400

    data["owner_id"] = user_id

    result = add_appointment(data)

    return jsonify(result)


# ==============================
# 📄 GET USER APPOINTMENTS
# ==============================

@appointment_bp.route("/get", methods=["GET"])
@jwt_required()
def get_appointments_route():

    user_id = get_jwt_identity()

    result = get_appointments(user_id)

    return jsonify(result)


# ==============================
# 🧑‍⚕️ GET ALL APPOINTMENTS (VET)
# ==============================

@appointment_bp.route("/vet/all", methods=["GET"])
@jwt_required()
@role_required("vet")
def get_all_appointments():

    appointments = get_all_appointments_service()

    return jsonify(appointments)


# ==============================
# 🧑‍⚕️ UPDATE STATUS (VET)
# ==============================

@appointment_bp.route("/vet/update/<appointment_id>", methods=["PUT"])
@jwt_required()
@role_required("vet")
def update_status(appointment_id):

    data = request.json

    if not data or not data.get("status"):
        return jsonify({
            "error": "Status required"
        }), 400

    result = update_appointment_status(
        appointment_id,
        data.get("status")
    )

    return jsonify(result)