from mongo_config import db
from datetime import datetime


def create_invoice(data):

    invoice = {

        "pet_id": data.get("pet_id"),

        "owner_id": data.get("owner_id"),

        "services": data.get("services", []),

        "amount": float(data.get("amount")),

        "date": datetime.utcnow().strftime("%Y-%m-%d"),

        "status": "unpaid"

    }

    db.invoices.insert_one(invoice)

    return {
        "message": "Invoice created successfully"
    }


def get_invoices(owner_id):

    invoices = db.invoices.find({
        "owner_id": owner_id
    })

    result = []

    for i in invoices:

        i["_id"] = str(i["_id"])

        result.append(i)

    return result