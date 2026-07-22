from app.graph.workflow import workflow
from app.services.ticket_service import TicketService
from app.vision.image_analyzer import analyze_image
from app.services.history_service import HistoryService

class TicketProcessor:

    @staticmethod
    def process(ticket):
        
        history = HistoryService.get_chat_history(
            ticket["ticket_id"]
        )

        state = {

            "thread_id": str(ticket["ticket_id"]),

            "customer_name": ticket["Name"],

            "customer_email": ticket["Email"],

            "customer_message": ticket["Message"],

            # New fields
            "image_path": ticket.get("image_path"),
            "image_description": "",

            "classification": {},

            "context": "",

            "subject": "",

            "reply": "",

            "supervisor": {},

            "email_status": {},
            
            "history": history,

        }

        if state["image_path"]:

            print("===== ANALYZING IMAGE =====")

            state["image_description"] = analyze_image(
                state["image_path"]
            )

            print(state["image_description"])

        result = workflow.invoke(state)
        print(result["supervisor"])
        supervisor = result["supervisor"]

        print("===== WORKFLOW FINISHED =====")
        print(result)

        print("===== SAVING TICKET =====")

        ticket_data = {
            "thread_id": state["thread_id"],
            "customer_name": state["customer_name"],
            "customer_email": state["customer_email"],
            "issue": state["customer_message"],
            "priority": supervisor["priority"],
            "status": (
                "Pending Review"
                if supervisor["decision"] == "HUMAN_APPROVAL"
                else "Completed"
            )
        }

        print(ticket_data)



        if supervisor["decision"] == "HUMAN_APPROVAL":

            TicketService.update_ticket(
                ticket_id=int(ticket_data["thread_id"]),
                subject=result["subject"],
                priority=supervisor["priority"],
                status="Pending Review"
            )

            TicketService.add_pending_review(
                ticket_id=int(ticket_data["thread_id"]),
                ai_reply=result["reply"],
                review_reason=supervisor["reason"]
            )

            print("===== SENT FOR MANAGER REVIEW =====")

            return result


        # AUTO APPROVE

        TicketService.update_ticket(
            ticket_id=int(ticket_data["thread_id"]),
            subject=result["subject"],
            priority=supervisor["priority"],
            status="Completed"
        )

        print("===== AUTO APPROVED =====")

        return result