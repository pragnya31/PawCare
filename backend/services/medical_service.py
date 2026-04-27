from mongo_config import db
from datetime import datetime


def add_medical_record(data):

    record = {

        "pet_id": data.get("pet_id"),

        "owner_id": data.get("owner_id"),

        "visit_date": data.get("visit_date"),

        "symptoms": data.get("symptoms"),

        "diagnosis": data.get("diagnosis"),

        "treatment": data.get("treatment"),

        "vet_name": data.get("vet_name"),

        "notes": data.get("notes"),

        "created_at": datetime.utcnow()

    }

    db.medical_records.insert_one(record)

    return {
        "message": "Medical record added successfully"
    }


def get_medical_records(pet_id, owner_id):

    records = db.medical_records.find({
        "pet_id": pet_id,
        "owner_id": owner_id
    })

    result = []

    for r in records:

        r["_id"] = str(r["_id"])

        result.append(r)

    return result