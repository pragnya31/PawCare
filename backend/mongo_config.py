import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError("MONGO_URI not found in .env file")

client = MongoClient(MONGO_URI)

db = client["pawcare"]

db.users.create_index("email", unique=True)
db.pets.create_index("owner_id")
db.appointments.create_index("owner_id")
db.vaccinations.create_index("pet_id")
db.medical_records.create_index("pet_id")
db.invoices.create_index("owner_id")