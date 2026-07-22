from app.database.connection import Database

from app.models.conversation_state import ConversationState


class ConversationMemory:

    @staticmethod
    def create():

        cursor = Database.get_cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversation_state(

            thread_id TEXT PRIMARY KEY,

            state TEXT

        )
        """)

        Database.commit()

    @staticmethod
    def get(thread_id):

        cursor = Database.get_cursor()

        cursor.execute("""

        SELECT state

        FROM conversation_state

        WHERE thread_id=%s

        """, (thread_id,))

        row = cursor.fetchone()

        if row is None:

            return ConversationState.IDLE

        return ConversationState(row[0])

    @staticmethod
    def set(thread_id, state):

        cursor = Database.get_cursor()

        cursor.execute("""

        INSERT INTO conversation_state(

            thread_id,

            state

        )

        VALUES(%s,%s)

        ON CONFLICT(thread_id)

        DO UPDATE

        SET state=EXCLUDED.state

        """, (thread_id, state.value))

        Database.commit()