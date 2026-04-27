import pickle
import numpy as np

# Load models
with open("ml/animal_models.pkl", "rb") as f:
    animal_models = pickle.load(f)

with open("ml/mlb.pkl", "rb") as f:
    mlb = pickle.load(f)


# Severity dictionary
SEVERITY_OVERRIDE = {
    "parvovirus": "high",
    "rabies": "high",
    "distemper": "high",
    "foot_and_mouth_disease": "high"
}


def normalize_symptom(s):

    mapping = {
        'high fever':'fever',
        'weakness':'lethargy',
        'tired':'lethargy',
        'loss of appetite':'loss_of_appetite',
        'vomitting':'vomiting'
    }

    s = str(s).lower().strip()

    return mapping.get(s, s)


def get_severity(disease):

    disease = str(disease).lower()

    if disease in SEVERITY_OVERRIDE:
        return SEVERITY_OVERRIDE[disease]

    return "medium"


# 🚨 Emergency disease dictionary

EMERGENCY_DISEASES = {
    "parvovirus": "high",
    "rabies": "critical",
    "canine distemper": "high",
    "feline panleukopenia": "high",
    "foot_and_mouth_disease": "high"
}


def get_alert(severity, confidence, disease):

    # 🚨 Force emergency diseases
    if disease in EMERGENCY_DISEASES:

        return "🚨 EMERGENCY: Visit vet immediately!"

    # Normal logic
    if severity == "high":

        return "🚨 Serious condition — Visit vet soon."

    elif severity == "medium":

        return "⚠️ Monitor closely."

    else:

        return "✅ Mild condition."


# MAIN prediction function
def predict_disease(symptoms, animal):

    symptoms = [normalize_symptom(s) for s in symptoms]

    if animal not in animal_models:
        return []

    model = animal_models[animal]

    vec = mlb.transform([symptoms])

    features = np.concatenate(
        [vec, [[len(symptoms)]]],
        axis=1
    )

    probs = model.predict_proba(features)[0]

    classes = model.classes_

    top3_idx = probs.argsort()[-3:][::-1]

    results = []

    for i in top3_idx:

        disease = classes[i]
        confidence = float(probs[i])

        severity = get_severity(disease)

        results.append({
            "disease": disease,
            "severity": severity,
            "alert": get_alert(severity, confidence,disease)
        })

    return results