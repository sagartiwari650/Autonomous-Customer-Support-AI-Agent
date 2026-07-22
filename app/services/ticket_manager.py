from app.database.connection import Database
from app.services.ticket_service import TicketService


class TicketManager:

    @staticmethod
    def get_open_ticket(customer_email):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT id

            FROM tickets

            WHERE customer_email=%s
            AND status!='Closed'

            ORDER BY created_at DESC

            LIMIT 1
            """,
            (customer_email,)
        )

        row = cursor.fetchone()

        if row:

            return row[0]

        return None

    @staticmethod
    def create_or_continue(

        customer_name,
        customer_email,
        subject,
        issue,
        priority="Medium"

    ):

        ticket = TicketManager.get_open_ticket(

            customer_email

        )

        if ticket:
            
            TicketService.add_message(ticket, "customer", issue)

            return {

                "ticket_id": ticket,

                "new_ticket": False

            }

        ticket = TicketService.create_ticket(

            customer_name,

            customer_email,

            subject,

            issue,

            priority

        )

        return {

            "ticket_id": ticket,

            "new_ticket": True

        }