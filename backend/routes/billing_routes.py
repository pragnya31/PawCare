from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from utils.role_required import role_required

from services.billing_service import (
    create_invoice,
    get_invoices
)

billing_bp = Blueprint(
    "billing_bp",
    __name__
)


# ==============================
# ➕ CREATE INVOICE (OWNER)
# ==============================

@billing_bp.route("/create", methods=["POST"])
@jwt_required()
def create_invoice_route():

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

    if not data.get("amount"):
        return jsonify({
            "error": "amount required"
        }), 400

    data["owner_id"] = user_id

    result = create_invoice(data)

    return jsonify(result)


# ==============================
# 📄 GET INVOICES (OWNER)
# ==============================

@billing_bp.route("/get", methods=["GET"])
@jwt_required()
def get_invoices_route():

    user_id = get_jwt_identity()

    result = get_invoices(user_id)

    return jsonify(result)


# ==============================
# 🧑‍⚕️ CREATE INVOICE (VET)
# ==============================

@billing_bp.route("/vet/add", methods=["POST"])
@jwt_required()
@role_required("vet")
def create_invoice_vet():

    data = request.json

    if not data:
        return jsonify({
            "error": "Request body missing"
        }), 400

    if not data.get("pet_id"):
        return jsonify({
            "error": "pet_id required"
        }), 400

    if not data.get("amount"):
        return jsonify({
            "error": "amount required"
        }), 400

    result = create_invoice(data)

    return jsonify(result)