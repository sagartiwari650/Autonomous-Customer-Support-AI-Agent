from app.graph.state import SupportState

from app.services.classifier import classify

from app.services.reply import generate_reply

from app.services.supervisor import supervise

from app.services.email import EmailService

from app.rag.retriever import RAGRetriever

import json

from app.vision.image_analyzer import analyze_image



retriever = RAGRetriever()


def classify_node(state: SupportState):

    result = classify(
        state["customer_message"]
    )

    state["classification"] = json.loads(result)

    return state


def rag_node(state: SupportState):

    context = retriever.retrieve_context(
        state["customer_message"]
    )

    state["context"] = context

    return state


def reply_node(state: SupportState):

    reply = generate_reply(
        customer_name=state["customer_name"],
        customer_message=state["customer_message"],
        issue_type=state["classification"]["issue_type"],
        sentiment=state["classification"]["sentiment"],
        image_description=state["image_description"],
        context=state["context"],
        history=state["history"],
    )

    state["subject"] = reply.subject

    state["reply"] = reply.body

    return state



def supervisor_node(state: SupportState):

    decision = supervise(

        customer_message=state["customer_message"],

        ai_reply=state["reply"]

    )

    state["supervisor"]={

        "decision":decision.decision.value,

        "priority":decision.priority,

        "reason":decision.reason

    }

    return state


def email_node(state: SupportState):

    result = EmailService.send_email(

        recipient=state["customer_email"],

        subject=state["subject"],

        body=state["reply"]

    )

    state["email_status"] = result

    return state

def vision_node(state):

    print("===== VISION NODE =====")

    print("Image Path:", state.get("image_path"))

    state["image_description"] = ""

    if state.get("image_path"):

        print("Calling Vision API...")

        state["image_description"] = analyze_image(
            state["image_path"]
        )

        print(state["image_description"])

    return state