import requests

BASE_URL = "http://127.0.0.1:8000"


def send_message(ticket_id, name, email, message, image=None):

    data = {
        "ticket_id": ticket_id if ticket_id else "",
        "customer_name": name,
        "customer_email": email,
        "message": message,
    }

    files = None

    if image is not None:
        files = {
            "image": (
                image.name,
                image.getvalue(),
                image.type,
            )
        }

    response = requests.post(
        f"{BASE_URL}/customer/chat",
        data=data,
        files=files,
    )

    response.raise_for_status()

    return response.json()