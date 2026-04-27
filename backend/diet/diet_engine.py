# ==============================
# IMPORT DATA
# ==============================

from diet.disease_diet import DISEASE_DIET
from diet.food_data import FOOD_SAFETY


# ==============================
# DISEASE NORMALIZATION
# ==============================

DISEASE_MAPPING = {

    "parvo": "parvovirus",
    "cpv": "parvovirus",

    "distemper": "canine distemper",

    "gastro": "gastroenteritis",

    # COMMON CONDITIONS
    "fever": "fever",
    "vomiting": "vomiting",
    "diarrhea": "diarrhea",

    "high fever": "fever",
    "temperature": "fever",

    "throwing up": "vomiting",
    "loose motion": "diarrhea"
}


# ==============================
# 🥗 DISEASE DIET FUNCTION
# ==============================

def get_disease_diet(disease):

    if not disease:

        return {

            "recommended": [
                "fresh water",
                "boiled rice",
                "light meals"
            ],

            "avoid": [
                "milk",
                "spicy food",
                "oily food"
            ],

            "tip":
            "⚠️ No disease detected. Feed light meals."
        }

    disease = disease.lower().strip()

    disease = DISEASE_MAPPING.get(
        disease,
        disease
    )


    # If disease found

    if disease in DISEASE_DIET:

        data = DISEASE_DIET[disease]

        return {

            "recommended":
            data.get("recommended", []),

            "avoid":
            data.get("avoid", []),

            "tip":
            f"💡 Follow recommended diet for {disease}"

        }


    # If disease NOT found

    return {

        "recommended": [
            "fresh water",
            "boiled rice",
            "light meals"
        ],

        "avoid": [
            "milk",
            "spicy food",
            "oily food"
        ],

        "tip":
        f"⚠️ Limited data for {disease}"
    }


# ==============================
# 🥩 FOOD SAFETY CHECK
# ==============================

def check_food_safety(animal, food):

    # Fix lowercase conversion
    animal = animal.lower().strip()
    food = food.lower().strip()

    print("ANIMAL:", animal)
    print("FOOD:", food)
    print("FOOD LIST:", FOOD_SAFETY.get(animal))

    # Animal not supported
    if animal not in FOOD_SAFETY:

        return {

            "status": "caution",

            "message":
            f"⚠️ Limited food safety data for {animal}"

        }

    # Dangerous food
    if food in FOOD_SAFETY[animal]:

        return {

            "status": "danger",

            "message":
            f"{food} is NOT safe for {animal}"

        }

    # Safe food
    return {

        "status": "safe",

        "message":
        f"{food} appears safe for {animal}"

    }
    # Safe food

    return {

        "status": "safe",

        "message":
        f"{food} appears safe for {animal}"

    }


# ==============================
# 🐾 NEW PET OWNER FOOD GUIDE
# ==============================

def get_food_guide(animal):

    animal = animal.lower().strip()

    if animal not in FOOD_SAFETY:

        return {

            "animal": animal,

            "danger": []

        }


    return {

        "animal": animal,

        "danger":
        FOOD_SAFETY[animal]

    }