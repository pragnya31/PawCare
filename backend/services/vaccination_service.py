from mongo_config import db

def add_vaccination(data):

    vaccination = {
        "pet_id": data["pet_id"],
        "vaccine_name": data["vaccine_name"],
        "last_given_date": data.get("last_given_date"),
        "next_due_date": data.get("next_due_date"),
        "status": "active"
    }

    db.vaccinations.insert_one(vaccination)

    return {
        "message": "Vaccination added successfully"
    }


def get_vaccinations(pet_id):

    vaccinations = db.vaccinations.find({
        "pet_id": pet_id
    })

    result = []

    for v in vaccinations:
        v["_id"] = str(v["_id"])
        result.append(v)

    return result