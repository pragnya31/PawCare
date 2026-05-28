from mongo_config import db
import bcrypt


def register_user(data):

    email = data["email"].strip().lower()
    password = data["password"]

    existing_user = db.users.find_one({"email": email})

    if existing_user:
        return {"error": "User already exists"}

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    role = data.get("role", "owner")

    if role not in ["owner", "vet"]:
        role = "owner"

    user = {
        "name": data["name"].strip(),
        "email": email,
        "password": hashed_password,
        "role": role
    }

    db.users.insert_one(user)

    return {
        "message": f"{role.capitalize()} registered successfully"
    }


def login_user(data):

    email = data["email"].strip().lower()
    password = data["password"]

    user = db.users.find_one({"email": email})

    if not user:
        print("USER NOT FOUND")
        return None

    stored_password = user["password"]

    # Convert Mongo Binary/string to bytes if needed
    if isinstance(stored_password, str):
        stored_password = stored_password.encode("utf-8")

    print("USER FOUND:", user["email"])

    if bcrypt.checkpw(
        password.encode("utf-8"),
        stored_password
    ):
        return user

    print("PASSWORD WRONG")
    return None