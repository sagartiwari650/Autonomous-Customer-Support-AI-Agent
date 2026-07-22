from typing import TypedDict


class SupportState(TypedDict):

    thread_id: str

    customer_name: str

    customer_email: str

    customer_message: str

    classification: dict

    context: str

    subject: str

    reply: str

    supervisor: dict

    email_status: dict
    
    image_path: str | None
    
    image_description: str
    
    history: str