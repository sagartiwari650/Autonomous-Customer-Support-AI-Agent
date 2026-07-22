import uuid

from app.database.connection import Database


class TicketService:

    # ==========================================
    # CREATE TICKET
    # ==========================================

    @staticmethod
    def create_ticket(

        customer_name,
        customer_email,
        subject,
        issue,
        priority="Medium"

    ):

        cursor = Database.get_cursor()

        ticket_number = f"TKT-{uuid.uuid4().hex[:8].upper()}"

        cursor.execute(
            """
            INSERT INTO tickets(

                ticket_number,
                customer_name,
                customer_email,
                subject,
                issue,
                priority

            )

            VALUES(%s,%s,%s,%s,%s,%s)

            RETURNING id
            """,
            (
                ticket_number,
                customer_name,
                customer_email,
                subject,
                issue,
                priority
            )
        )

        ticket_id = cursor.fetchone()[0]

        Database.commit()

        TicketService.add_event(
            ticket_id,
            "Ticket Created"
        )

        return ticket_id
    
    # ==========================================
    # ADD MESSAGE
    # ==========================================

    @staticmethod
    def add_message(

        ticket_id,
        sender,
        message,
        image_path=None

    ):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            INSERT INTO ticket_messages
            (ticket_id, sender, message, image_path)
            VALUES (%s, %s, %s, %s)
            """,
            (
                ticket_id,
                sender,
                message,
                image_path
            )
        )

        Database.commit()

    # ==========================================
    # ADD EVENT
    # ==========================================

    @staticmethod
    def add_event(

        ticket_id,
        event

    ):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            INSERT INTO ticket_events(

                ticket_id,
                event

            )

            VALUES(%s,%s)
            """,
            (
                ticket_id,
                event
            )
        )

        Database.commit()
        
    # ==========================================
    # GET TICKET
    # ==========================================

    @staticmethod
    def get_ticket(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT *

            FROM tickets

            WHERE id=%s
            """,
            (ticket_id,)
        )

        return cursor.fetchone()
    
    
    # ==========================================
    # CUSTOMER TICKETS
    # ==========================================

    @staticmethod
    def customer_tickets(email):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT *

            FROM tickets

            WHERE customer_email=%s

            ORDER BY created_at DESC
            """,
            (email,)
        )

        return cursor.fetchall()


    # ==========================================
    # GET MESSAGES
    # ==========================================

    @staticmethod
    def get_messages(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT
                sender,
                message,
                image_path,
                created_at
            FROM ticket_messages
            WHERE ticket_id=%s
            ORDER BY created_at
            """,
            (ticket_id,)
        )

        return cursor.fetchall()
    

    # ==========================================
    # CLOSE TICKET
    # ==========================================

    @staticmethod
    def close_ticket(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            UPDATE tickets

            SET

                status='Closed',

                closed_at=NOW(),

                updated_at=NOW()

            WHERE id=%s
            """,
            (ticket_id,)
        )

        Database.commit()

        TicketService.add_event(
            ticket_id,
            "Ticket Closed"
        )
        
    # ==========================================
    # MANAGER REPLY
    # ==========================================

    @staticmethod
    def manager_reply(ticket_id, message):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            INSERT INTO ticket_messages(
                ticket_id,
                sender,
                message
            )
            VALUES(%s,%s,%s)
            """,
            (
                ticket_id,
                "manager",
                message
            )
        )

        cursor.execute(
            """
            UPDATE tickets
            SET
                status='In Progress',
                updated_at=NOW()
            WHERE id=%s
            """,
            (ticket_id,)
        )

        Database.commit()

        TicketService.add_event(
            ticket_id,
            "Manager Replied"
        )
        
        
    # ==========================================
    # UPDATE PRIORITY
    # ==========================================

    @staticmethod
    def update_priority(ticket_id, priority):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            UPDATE tickets
            SET
                priority=%s,
                updated_at=NOW()
            WHERE id=%s
            """,
            (
                priority,
                ticket_id
            )
        )

        Database.commit()

        TicketService.add_event(
            ticket_id,
            f"Priority changed to {priority}"
        )
        


    @staticmethod
    def update_ticket(ticket_id, subject, priority, status):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            UPDATE tickets
            SET
                subject=%s,
                priority=%s,
                status=%s,
                updated_at=NOW()
            WHERE id=%s
            """,
            (
                subject,
                priority,
                status,
                ticket_id
            )
        )

        Database.commit()

        TicketService.add_event(
            ticket_id,
            "Ticket Updated"
        )

    @staticmethod
    def add_pending_review(ticket_id, ai_reply, review_reason):

        cursor = Database.get_cursor()

        cursor.execute("""
            INSERT INTO pending_reviews(
                ticket_id,
                ai_reply,
                review_reason
            )
            VALUES(%s,%s,%s)
        """, (
            ticket_id,
            ai_reply,
            review_reason
        ))

        Database.commit()
        
        
    @staticmethod
    def get_pending_reviews():

        cursor = Database.get_cursor()

        cursor.execute("""
            SELECT
                pr.ticket_id,
                t.customer_name,
                t.customer_email,
                t.subject,
                t.priority,
                pr.ai_reply,
                pr.review_reason

            FROM pending_reviews pr

            JOIN tickets t
            ON pr.ticket_id=t.id

            WHERE pr.status='Pending'

            ORDER BY pr.created_at
        """)

        return cursor.fetchall()

    @staticmethod
    def get_pending_review(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute("""
            SELECT

                ai_reply,
                review_reason

            FROM pending_reviews

            WHERE ticket_id=%s
            AND status='Pending'
        """, (ticket_id,))

        return cursor.fetchone()



    @staticmethod
    def approve_review(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute("""
            UPDATE pending_reviews

            SET

                status='Approved',

                reviewed_at=NOW()

            WHERE ticket_id=%s
        """, (ticket_id,))

        Database.commit()
        
    @staticmethod
    def complete_ticket(ticket_id):

        cursor = Database.get_cursor()

        cursor.execute("""
            UPDATE tickets
            SET
                status='Completed',
                updated_at=NOW()
            WHERE id=%s
        """, (ticket_id,))

        Database.commit()
        
    @staticmethod
    def edit_and_send(ticket_id, message):

        cursor = Database.get_cursor()

        # Save manager's final reply
        cursor.execute("""
            INSERT INTO ticket_messages(
                ticket_id,
                sender,
                message
            )
            VALUES(%s,%s,%s)
        """, (
            ticket_id,
            "manager",
            message
        ))

        # Mark review approved
        cursor.execute("""
            UPDATE pending_reviews
            SET
                status='Approved',
                reviewed_at=NOW()
            WHERE ticket_id=%s
        """, (ticket_id,))

        # Complete ticket
        cursor.execute("""
            UPDATE tickets
            SET
                status='Completed',
                updated_at=NOW()
            WHERE id=%s
        """, (ticket_id,))

        Database.commit()

        TicketService.add_event(
            ticket_id,
            "Manager Approved Reply"
        )        