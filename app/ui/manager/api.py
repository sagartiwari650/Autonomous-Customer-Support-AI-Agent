import requests

BASE = "http://127.0.0.1:8000"


def login(email,password):

    return requests.post(

        f"{BASE}/manager/login",

        json={

            "email":email,

            "password":password

        }

    ).json()



def pending_reviews():

    return requests.get(
        f"{BASE}/manager/pending"
    ).json()


def conversation(ticket_id):

    return requests.get(
        f"{BASE}/manager/conversation/{ticket_id}"
    ).json()


def approve(ticket_id):

    return requests.post(
        f"{BASE}/manager/approve/{ticket_id}"
    ).json()


def reject(ticket_id):

    return requests.post(

        f"{BASE}/manager/reject/{ticket_id}"

    ).json()


def send_reply(ticket_id,reply):

    return requests.post(

        f"{BASE}/manager/reply",

        json={

            "ticket_id":ticket_id,

            "message":reply

        }

    ).json()
    
def edit_and_send(ticket_id, message):

    return requests.post(

        f"{BASE}/manager/edit-send",

        json={

            "ticket_id": ticket_id,

            "message": message

        }

    ).json()