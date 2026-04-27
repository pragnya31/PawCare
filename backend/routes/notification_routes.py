from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from services.notification_service import (
    get_notifications,
    mark_notification_read
)

notification_bp = Blueprint(
    "notification_bp",
    __name__
)


@notification_bp.route("/get", methods=["GET"])
@jwt_required()
def get_notification_route():

    user_id = get_jwt_identity()
    claims = get_jwt()
    role = claims.get("role", "owner")

    result = get_notifications(user_id, role)

    return jsonify(result)


@notification_bp.route("/read/<notification_id>", methods=["PUT"])
@jwt_required()
def mark_read_route(notification_id):

    result = mark_notification_read(notification_id)

    return jsonify(result)