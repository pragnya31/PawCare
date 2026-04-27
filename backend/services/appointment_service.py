from mongo_config import db
from bson import ObjectId
from services.notification_service import create_notification


def add_appointment(data):

    appointment = {
        "pet_id": data["pet_id"],
        "owner_id": data["owner_id"],
        "date": data["date"],
        "time": data["time"],
        "doctor": data["doctor"],
        "status": "Pending"
    }

    db.appointments.insert_one(appointment)

    create_notification(
        data["owner_id"],
        "owner",
        "Appointment Request Sent",
        f"Your appointment request for {data['date']} at {data['time']} has been sent."
    )

    create_notification(
        "vet",
        "vet",
        "New Appointment Request",
        f"A new appointment request is waiting for approval on {data['date']} at {data['time']}."
    )

    return {
        "message": "Appointment request sent"
    }


def get_appointments(owner_id):

    appointments = db.appointments.find({
        "owner_id": owner_id
    })

    result = []

    for appt in appointments:
        appt["_id"] = str(appt["_id"])
        result.append(appt)

    return result


def get_all_appointments_service():

    appointments = list(db.appointments.find())

    for a in appointments:
        a["_id"] = str(a["_id"])

    return appointments


def update_appointment_status(appointment_id, status):

    appointment = db.appointments.find_one({
        "_id": ObjectId(appointment_id)
    })

    if not appointment:
        return {
            "error": "Appointment not found"
        }

    db.appointments.update_one(
        {"_id": ObjectId(appointment_id)},
        {"$set": {"status": status}}
    )

    owner_id = appointment.get("owner_id")

    if status == "Approved":

        create_notification(
            owner_id,
            "owner",
            "Appointment Approved",
            "Your appointment has been approved by the veterinarian."
        )

    elif status == "Rejected":

        create_notification(
            owner_id,
            "owner",
            "Appointment Rejected",
            "Your appointment request was rejected. Please choose another time."
        )

    elif status == "Completed":

        create_notification(
            owner_id,
            "owner",
            "Appointment Completed",
            "Your appointment has been marked as completed."
        )

    return {
        "message": f"Appointment {status}"
    }