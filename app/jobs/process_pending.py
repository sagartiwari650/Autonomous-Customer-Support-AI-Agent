from app.connectors.google_sheets import GoogleSheets

from app.services.ticket_processor import TicketProcessor


sheet = GoogleSheets()

tickets = sheet.get_pending_tickets()


for index, ticket in enumerate(tickets, start=2):

    print("=" * 80)

    print(ticket["Name"])

    result = TicketProcessor.process(ticket)

    classification = result["classification"]

    sentiment = classification["sentiment"]

    issue = classification["issue_type"]

    reply = result["reply"]

    decision = result["supervisor"]["decision"]

    sheet.update_pending_ticket(

        index,

        sentiment,

        issue,

        reply

    )

    if decision == "AUTO_APPROVE":

        sheet.move_to_processed(

            ticket,

            sentiment,

            issue,

            reply

        )

        sheet.delete_pending(index)

        print("✓ Auto Approved")

    else:

        print("✓ Waiting Human Approval")