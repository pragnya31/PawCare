from mongo_config import db

test_data = {
    "test": "MongoDB working"
}

db.test_collection.insert_one(test_data)

print("MongoDB Connected Successfully!")