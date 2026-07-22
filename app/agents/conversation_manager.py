from app.agents.router import route

from app.memory.conversation_state import ConversationMemory

from app.models.conversation_state import ConversationState


class ConversationManager:

    @staticmethod
    def next_state(

        thread_id,

        message,

    ):

        state = ConversationMemory.get(

            thread_id

        )

        if state == ConversationState.COLLECTING_TICKET:

            return state

        if state == ConversationState.PROCESSING_TICKET:

            return state

        decision = route(message)

        if decision == "support":

            ConversationMemory.set(

                thread_id,

                ConversationState.COLLECTING_TICKET

            )

            return ConversationState.COLLECTING_TICKET

        ConversationMemory.set(

            thread_id,

            ConversationState.GENERAL_CHAT

        )

        return ConversationState.GENERAL_CHAT

    @staticmethod
    def start_processing(

        thread_id,

    ):

        ConversationMemory.set(

            thread_id,

            ConversationState.PROCESSING_TICKET

        )

    @staticmethod
    def waiting_human(

        thread_id,

    ):

        ConversationMemory.set(

            thread_id,

            ConversationState.WAITING_HUMAN

        )

    @staticmethod
    def complete(

        thread_id,

    ):

        ConversationMemory.set(

            thread_id,

            ConversationState.COMPLETED

        )

    @staticmethod
    def reset(

        thread_id,

    ):

        ConversationMemory.set(

            thread_id,

            ConversationState.IDLE

        )


    @staticmethod
    def finish(thread_id):
        ConversationManager.reset(thread_id)