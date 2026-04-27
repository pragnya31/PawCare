# ==========================================
# EMERGENCY RULES
# ==========================================

EMERGENCY_DISEASES = {

    "parvovirus": "CRITICAL",
    "rabies": "CRITICAL",
    "canine distemper": "HIGH",
    "gastroenteritis": "MEDIUM",
    "fever": "LOW"
}

DANGER_SYMPTOMS = [

    "bloody diarrhea",
    "seizure",
    "collapse",
    "unconscious",
    "blood vomit"
]


def check_emergency(disease, symptoms):

    disease = (disease or "").lower()

    level = EMERGENCY_DISEASES.get(
        disease,
        "LOW"
    )

    symptoms = [
        s.lower() for s in symptoms
    ]

    symptom_risk = any(
        s in DANGER_SYMPTOMS
        for s in symptoms
    )

    # 🚨 CRITICAL
    if level == "CRITICAL" or symptom_risk:

        return {
            "status": "EMERGENCY",
            "message":
                "🚨 CRITICAL: Visit vet immediately!"
        }

    # ⚠️ HIGH
    if level == "HIGH":

        return {
            "status": "HIGH",
            "message":
                "⚠️ High risk: Consult vet ASAP"
        }

    # ⚠️ MEDIUM
    if level == "MEDIUM":

        return {
            "status": "MEDIUM",
            "message":
                "⚠️ Monitor closely"
        }

    # ✅ SAFE
    return {
        "status": "SAFE",
        "message":
            "✅ Mild condition"
    }