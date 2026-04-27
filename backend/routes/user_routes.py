from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from services.user_service import register_user, login_user

user_bp = Blueprint("user_bp", __name__)


@user_bp.route("/register", methods=["POST"])
def register():

    data = request.json

    if not data:
        return jsonify({"error": "Request body missing"}), 400

    if not data.get("name"):
        return jsonify({"error": "Name required"}), 400

    if not data.get("email"):
        return jsonify({"error": "Email required"}), 400

    if not data.get("password"):
        return jsonify({"error": "Password required"}), 400

    role = data.get("role", "owner")
    if role not in ["owner", "vet"]:
        role = "owner"

    result = register_user({
        "name": data["name"],
        "email": data["email"],
        "password": data["password"],
        "role": role
    })

    return jsonify(result)


@user_bp.route("/login", methods=["POST"])
def login():
    print("LOGIN DATA:", request.json)

    data = request.json

    if not data:
        return jsonify({"error": "Request body missing"}), 400

    if not data.get("email"):
        return jsonify({"error": "Email required"}), 400

    if not data.get("password"):
        return jsonify({"error": "Password required"}), 400

    user = login_user(data)

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(
        identity=str(user["_id"]),
        additional_claims={
            "role": user.get("role", "owner")
        }
    )

    return jsonify({
        "message": "Login successful",
        "token": token,
        "role": user.get("role", "owner")
    })