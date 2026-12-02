ticket = {
    "id": 101,
    "message": "Unable to login to my account"
}

message = ticket["message"]

clean_message = message.strip().lower()

if "invoice" in clean_message:
    category = "Billing",
elif "login" in clean_message:
    category = "Account"
else:
    category = "General"

result = {
    "ticket_id": ticket["id"],
    "message": ticket["message"],
    "predicted_category": category
}

print(result)