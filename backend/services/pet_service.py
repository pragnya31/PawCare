from mongo_config import db
from bson import ObjectId


def add_pet(data):

    pet = {
        "name": data["name"],
        "species": data["species"],
        "breed": data.get("breed", ""),
        "age": data["age"],
        "owner_id": str(data["owner_id"])
    }

    db.pets.insert_one(pet)

    return {
        "message": "Pet added successfully"
    }


def get_pets(owner_id):

    owner_id = str(owner_id)

    pets = db.pets.find({
        "owner_id": owner_id
    })

    result = []

    for pet in pets:
        pet["_id"] = str(pet["_id"])
        result.append(pet)

    print("OWNER ID:", owner_id)
    print("PETS FOUND:", result)

    return result


def get_all_pets():

    pets = db.pets.find()

    result = []

    for pet in pets:
        pet["_id"] = str(pet["_id"])
        result.append(pet)

    return result


def update_pet(pet_id, data):

    update_data = {}

    if data.get("name"):
        update_data["name"] = data["name"]

    if data.get("species"):
        update_data["species"] = data["species"]

    if data.get("breed"):
        update_data["breed"] = data["breed"]

    if data.get("age"):
        update_data["age"] = data["age"]

    db.pets.update_one(
        {"_id": ObjectId(pet_id)},
        {"$set": update_data}
    )

    return {
        "message": "Pet updated successfully"
    }


def delete_pet(pet_id):

    db.pets.delete_one({
        "_id": ObjectId(pet_id)
    })

    return {
        "message": "Pet deleted successfully"
    }