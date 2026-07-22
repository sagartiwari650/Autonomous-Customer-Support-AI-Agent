from apscheduler.schedulers.blocking import BlockingScheduler

from app.connectors.google_sheets import GoogleSheets

from app.services.ticket_processor import TicketProcessor


sheet = GoogleSheets()


def process_pending():

    tickets = sheet.get_pending_tickets()

    if not tickets:

        print("No pending tickets.")

        return

    print(f"\nProcessing {len(tickets)} tickets...\n")

    rows_to_delete = []

    for row_number, ticket in enumerate(tickets, start=2):

        try:

            result = TicketProcessor.process(ticket)

            classification = result["classification"]

            sentiment = classification["sentiment"]

            issue_type = classification["issue_type"]

            reply = result["reply"]

            decision = result["supervisor"]["decision"]

            sheet.update_pending_ticket(

                row_number,

                sentiment,

                issue_type,

                reply

            )

            if decision == "AUTO_APPROVE":

                sheet.move_to_processed(

                    ticket,

                    sentiment,

                    issue_type,

                    reply

                )

                rows_to_delete.append(row_number)

                print(f"✓ {ticket['Name']} -> Auto Approved")

            else:

                print(f"✓ {ticket['Name']} -> Waiting Human Approval")

        except Exception as e:

            print(e)

    # Delete from bottom to top
    for row in reversed(rows_to_delete):

        sheet.delete_pending(row)


scheduler = BlockingScheduler()

scheduler.add_job(

    process_pending,

    "interval",

    seconds=30,

    max_instances=1,

)

print("=" * 70)
print("Customer Support AI Agent Started")
print("Watching Google Sheets...")
print("=" * 70)

process_pending()

scheduler.start()