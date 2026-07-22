from app.database.connection import Database


class HistoryService:

    @staticmethod
    def get_conversations(email):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT

                id,
                subject,
                status,
                created_at

            FROM tickets

            WHERE customer_email = %s

            ORDER BY created_at DESC
            """,
            (email,)
        )

        return cursor.fetchall()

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
    
    @staticmethod
    def get_chat_history(ticket_id):

        messages = HistoryService.get_messages(ticket_id)

        history = []

        for sender, message, image_path, created_at in messages:

            role = "User" if sender == "customer" else "Assistant"

            history.append(f"{role}: {message}")

        return "\n".join(history)