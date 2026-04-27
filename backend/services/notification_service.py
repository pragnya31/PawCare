from mongo_config import db
from datetime import datetime
from bson import ObjectId


def create_notification(user_id, role, title, message):

    notification = {
        "user_id": user_id,
        "role": role,
        "title": title,
        "message": message,
        "read": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    db.notifications.insert_one(notification)

    return {
        "message": "Notification created"
    }


def get_notifications(user_id, role):

    if role == "vet":
        query = {
            "role": "vet"
        }
    else:
        query = {
            "user_id": user_id
        }

    notifications = db.notifications.find(query).sort("created_at", -1)

    result = []

    for n in notifications:
        n["_id"] = str(n["_id"])
        result.append(n)

    return result


def mark_notification_read(notification_id):

    db.notifications.update_one(
        {"_id": ObjectId(notification_id)},
        {"$set": {"read": True}}
    )

    return {
        "message": "Notification marked as read"
    }