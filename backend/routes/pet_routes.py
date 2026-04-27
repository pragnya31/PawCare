from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from utils.role_required import role_required

from services.pet_service import (
    add_pet,
    get_pets,
    get_all_pets,
    update_pet,
    delete_pet
)

pet_bp = Blueprint("pet_bp", __name__)


@pet_bp.route("/add_pet", methods=["POST"])
@jwt_required()
def add_pet_route():

    user_id = get_jwt_identity()
    data = request.json

    print("ADD PET USER:", user_id)
    print("ADD PET DATA:", data)

    if not data:
        return jsonify({"error": "Request body missing"}), 400

    if not data.get("name"):
        return jsonify({"error": "Pet name required"}), 400

    if not data.get("species"):
        return jsonify({"error": "Species required"}), 400

    if not data.get("age"):
        return jsonify({"error": "Age required"}), 400

    data["owner_id"] = str(user_id)

    result = add_pet(data)

    return jsonify(result)


@pet_bp.route("/get_pets", methods=["GET"])
@jwt_required()
def get_pets_route():

    user_id = get_jwt_identity()

    print("GET PETS USER:", user_id)

    pets = get_pets(str(user_id))

    return jsonify(pets)


@pet_bp.route("/vet/all", methods=["GET"])
@jwt_required()
@role_required("vet")
def get_all_pets_route():

    pets = get_all_pets()

    return jsonify(pets)


@pet_bp.route("/update/<pet_id>", methods=["PUT"])
@jwt_required()
def update_pet_route(pet_id):

    data = request.json

    if not data:
        return jsonify({"error": "Request body missing"}), 400

    result = update_pet(pet_id, data)

    return jsonify(result)


@pet_bp.route("/delete/<pet_id>", methods=["DELETE"])
@jwt_required()
def delete_pet_route(pet_id):

    result = delete_pet(pet_id)

    return jsonify(result)