from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form
)
from pydantic import BaseModel


from app.agents.conversation_manager import ConversationManager
from app.agents.general_chat import general_chat
from app.agents.intake_agent import intake_agent

from app.memory.postgres_memory import PostgresMemory
from app.memory.conversation_state import ConversationState

from app.services.ticket_processor import TicketProcessor
from app.services.ticket_service import TicketService

from app.memory.conversation_state import ConversationMemory
from app.models.conversation_state import ConversationState

from app.utils.file_utils import save_image

from app.vision.image_analyzer import analyze_image

router = APIRouter(
    prefix="/customer",
    tags=["Customer"]
)


class ChatRequest(BaseModel):

    ticket_id: int | None = None

    customer_name: str

    customer_email: str

    message: str


@router.post("/chat")
async def customer_chat(
    ticket_id: int | None = Form(None),
    customer_name: str = Form(...),
    customer_email: str = Form(...),
    message: str = Form(...),
    image: UploadFile | None = File(None),
):

    # -------------------------
    # Save uploaded image
    # -------------------------

    image_path = None
    image_description = ""

    if image is not None:

        # Save image first
        image_path = save_image(image)

        # Analyze saved image
        image_description = analyze_image(image_path)

    # -------------------------
    # Create ticket if needed
    # -------------------------

    if ticket_id is None:

        ticket_id = TicketService.create_ticket(
            customer_name=customer_name,
            customer_email=customer_email,
            subject="Support Request",
            issue=message
        )

    # -------------------------
    # Save customer message
    # -------------------------

    TicketService.add_message(
        ticket_id,
        "customer",
        message,
        image_path
    )

    PostgresMemory.save_message(
        str(ticket_id),
        "customer",
        message
    )

    # -------------------------
    # Decide conversation state
    # -------------------------

    state = ConversationManager.next_state(
        str(ticket_id),
        message
    )

    # ------------------------------------------------
    # Continue completed ticket
    # ------------------------------------------------

    ticket = TicketService.get_ticket(ticket_id)

    if ticket and ticket[6] == "Completed":

        reply = general_chat(
            str(ticket_id),
            message
        )

        TicketService.add_message(
            ticket_id,
            "assistant",
            reply
        )

        PostgresMemory.save_message(
            str(ticket_id),
            "assistant",
            reply
        )

        return {
            "ticket_id": ticket_id,
            "type": "continue",
            "response": reply
        }

    # ------------------------------------------------
    # General Chat
    # ------------------------------------------------

    if state == ConversationState.GENERAL_CHAT:

        reply = general_chat(
            str(ticket_id),
            message
        )

        TicketService.add_message(
            ticket_id,
            "assistant",
            reply
        )

        PostgresMemory.save_message(
            str(ticket_id),
            "assistant",
            reply
        )

        return {
            "ticket_id": ticket_id,
            "type": "general",
            "response": reply
        }

    # ------------------------------------------------
    # Intake
    # ------------------------------------------------

    history = PostgresMemory.history(str(ticket_id))

    conversation = ""

    for row in history:
        conversation += f"{row[1]}: {row[2]}\n"

    conversation += f"\nImage Analysis:\n{image_description}"

    result = intake_agent(conversation=conversation, image_description=image_description)

    if not result.enough_information:

        TicketService.add_message(
            ticket_id,
            "assistant",
            result.follow_up_question
        )

        PostgresMemory.save_message(
            str(ticket_id),
            "assistant",
            result.follow_up_question
        )

        return {
            "ticket_id": ticket_id,
            "type": "intake",
            "response": result.follow_up_question
        }

    # ------------------------------------------------
    # Ticket Processing
    # ------------------------------------------------

    ConversationMemory.set(
        str(ticket_id),
        ConversationState.PROCESSING_TICKET
    )

    ticket = {
        "ticket_id": ticket_id,
        "timestamp": str(ticket_id),
        "Name": result.customer_name,
        "Email": result.customer_email,
        "Message": result.issue,

        # New field (not used yet)
        "image_path": image_path
    }

    workflow = TicketProcessor.process(ticket)

    TicketService.add_message(
        ticket_id,
        "assistant",
        workflow["reply"]
    )

    ConversationManager.reset(str(ticket_id))

    return {
        "ticket_id": ticket_id,
        "type": "support",
        "response": workflow["reply"],
        "classification": workflow["classification"],
        "supervisor": workflow["supervisor"]
    }
    
from app.services.ticket_service import TicketService

@router.get("/status/{ticket_id}")

def ticket_status(ticket_id: int):

    ticket = TicketService.get_ticket(ticket_id)

    if ticket is None:

        return {

            "status":"Not Found"

        }

    return {

        "thread_id":ticket[0],

        "customer_name":ticket[1],

        "customer_email":ticket[2],

        "issue":ticket[3],

        "priority":ticket[4],

        "status":ticket[5],

        "created_at":str(ticket[6])

    }
    
from app.services.history_service import HistoryService


@router.get("/history/{email}")

def history(email):

    rows = HistoryService.get_conversations(email)

    data = []

    for row in rows:
        
        data.append({

            "ticket_id": row[0],

            "subject": row[1],

            "status": row[2],

            "created_at": str(row[3])

        })

    return data


@router.get("/conversation/{ticket_id}")

def conversation(ticket_id: int):

    rows = HistoryService.get_messages(ticket_id)

    data = []

    for row in rows:

        data.append({

            "role": row[0],

            "message": row[1],
            
            "image_path": row[2]

        })

    return data

from app.services.profile_service import ProfileService


@router.get("/profile/{email}")
def profile(email):

    row = ProfileService.get_profile(email)

    if row is None:

        return {}

    return {

        "name": row[0],

        "email": row[1],

        "total": row[2],

        "completed": row[3] or 0,

        "pending": row[4] or 0,

        "last_activity": str(row[5])

    }