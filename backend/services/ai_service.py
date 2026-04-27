from ai.symptom_checker import pet_expert_system
from mongo_config import db
from datetime import datetime


def run_ai(data):

    symptoms = data.get("symptoms", [])
    pet_id = data.get("pet_id")

    if not symptoms:
        return {
            "error": "Symptoms required"
        }

    # Run AI model

    result = pet_expert_system(symptoms)

    # Safe condition extraction

    condition = result.get("condition", "Unknown")

    # Save log in MongoDB

    log = {
        "pet_id": pet_id,
        "symptoms": symptoms,
        "ai_condition": condition,
        "timestamp": datetime.utcnow()
    }

    db.ai_logs.insert_one(log)

    return result