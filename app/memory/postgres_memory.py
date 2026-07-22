from langchain_core.messages import (
    HumanMessage,
    AIMessage,
)

from app.database.connection import Database


class PostgresMemory:

    @staticmethod
    def save_message(
        thread_id: str,
        role: str,
        message: str,
    ):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            INSERT INTO conversations
            (
                thread_id,
                role,
                message
            )
            VALUES
            (
                %s,
                %s,
                %s
            )
            """,
            (
                thread_id,
                role,
                message,
            ),
        )

        Database.commit()

    @staticmethod
    def get_messages(thread_id: str):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT role, message
            FROM conversations
            WHERE thread_id=%s
            ORDER BY id ASC
            """,
            (thread_id,),
        )

        rows = cursor.fetchall()

        messages = []

        for role, message in rows:

            if role == "customer":

                messages.append(
                    HumanMessage(
                        content=message
                    )
                )

            elif role == "assistant":

                messages.append(
                    AIMessage(
                        content=message
                    )
                )

        return messages

    @staticmethod
    def clear(thread_id: str):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            DELETE FROM conversations
            WHERE thread_id=%s
            """,
            (thread_id,),
        )

        Database.commit()

    @staticmethod
    def history(thread_id: str):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT
                thread_id,
                role,
                message,
                created_at
            FROM conversations
            WHERE thread_id=%s
            ORDER BY id ASC
            """,
            (thread_id,),
        )

        return cursor.fetchall()