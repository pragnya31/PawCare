from pymongo import MongoClient

# MongoDB Atlas connection
MONGO_URI = "mongodb+srv://pawcare_user:Pawcare123@pawcare-cluster.rbwfdn3.mongodb.net/?appName=pawcare-cluster"

client = MongoClient(MONGO_URI)

db = client["pawcare"]
db.users.create_index("email", unique=True)
db.pets.create_index("owner_id")
db.appointments.create_index("owner_id")
db.vaccinations.create_index("pet_id")
db.medical_records.create_index("pet_id")
db.invoices.create_index("owner_id")
