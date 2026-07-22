from pydantic import BaseModel


class TicketRequest(BaseModel):

    thread_id: str

    customer_name: str

    customer_email: str

    customer_message: str


class TicketResponse(BaseModel):

    classification: dict

    subject: str

    reply: str

    supervisor: dict

    email_status: dict | None = None