from mongo_config import db
import bcrypt


# ==============================
# 📝 Register User
# ==============================

def register_user(data):

    existing_user = db.users.find_one({
        "email": data["email"]
    })

    if existing_user:
        return {
            "error": "User already exists"
        }

    hashed_password = bcrypt.hashpw(
        data["password"].encode("utf-8"),
        bcrypt.gensalt()
    )

    role = data.get("role", "owner")

    if role not in ["owner", "vet"]:
        role = "owner"

    user = {
        "name": data["name"],
        "email": data["email"],
        "password": hashed_password,
        "role": role
    }

    db.users.insert_one(user)

    return {
        "message": f"{role.capitalize()} registered successfully"
    }


# ==============================
# 🔐 Login User
# ==============================

def login_user(data):

    user = db.users.find_one({
        "email": data["email"]
    })

    if not user:
        return None

    stored_password = user["password"]

    if bcrypt.checkpw(
        data["password"].encode("utf-8"),
        stored_password
    ):
        return user

    return None