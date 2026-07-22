from fastapi import APIRouter
from app.services.ticket_service import TicketService
from app.database.connection import Database

router = APIRouter(
    prefix="/manager",
    tags=["Manager"]
)

from pydantic import BaseModel

class ReplyRequest(BaseModel):
    ticket_id: int
    message: str


class PriorityRequest(BaseModel):
    ticket_id: int
    priority: str
    
class EditReplyRequest(BaseModel):

    ticket_id: int

    message: str
    
from pydantic import BaseModel


class LoginRequest(BaseModel):
    email: str
    password: str


@router.get("/conversation/{ticket_id}")
def conversation(ticket_id: int):

    rows = TicketService.get_messages(ticket_id)

    data = []

    for row in rows:
        data.append({
            "role": row[0],
            "message": row[1]
        })

    return data



    
@router.get("/pending")
def pending():

    rows = TicketService.get_pending_reviews()

    data = []

    for row in rows:

        data.append({

            "ticket_id": row[0],

            "customer_name": row[1],

            "customer_email": row[2],

            "subject": row[3],

            "priority": row[4],

            "ai_reply": row[5],

            "reason": row[6]

        })

    return data

    
@router.post("/approve/{ticket_id}")
def approve(ticket_id: int):

    TicketService.approve_review(ticket_id)

    TicketService.complete_ticket(ticket_id)

    return {

        "success": True

    }
    
@router.post("/edit-send")
def edit_send(request: EditReplyRequest):

    TicketService.edit_and_send(

        request.ticket_id,

        request.message

    )

    return {

        "success": True

    }