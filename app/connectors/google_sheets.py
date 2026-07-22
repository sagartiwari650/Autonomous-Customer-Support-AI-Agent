import gspread

from google.oauth2.service_account import Credentials


class GoogleSheets:

    SCOPES = [

        "https://www.googleapis.com/auth/spreadsheets",

        "https://www.googleapis.com/auth/drive"

    ]

    def __init__(

        self,

        credentials_file="google_cred.json",

        spreadsheet_name="SupportTickets"

    ):

        credentials = Credentials.from_service_account_file(

            credentials_file,

            scopes=self.SCOPES

        )

        client = gspread.authorize(credentials)

        self.spreadsheet = client.open(spreadsheet_name)

    def pending_sheet(self):

        return self.spreadsheet.worksheet(

            "PendingTickets"

        )

    def processed_sheet(self):

        return self.spreadsheet.worksheet(

            "ProcessedTickets"

        )

    def get_pending_tickets(self):

        return self.pending_sheet().get_all_records()

    def delete_pending(self, row):

        self.pending_sheet().delete_rows(row)

    def append_processed(self, ticket):

        self.processed_sheet().append_row(ticket)
        
    def update_pending_ticket(

        self,

        row,

        sentiment,

        issue_type,

        reply,

    ):

        sheet = self.pending_sheet()

        sheet.update_cell(row, 6, sentiment)

        sheet.update_cell(row, 7, issue_type)

        sheet.update_cell(row, 8, reply)


    def move_to_processed(

        self,

        ticket,

        sentiment,

        issue_type,

        reply,

    ):

        self.processed_sheet().append_row([

            ticket["timestamp"],

            ticket["Name"],

            ticket["Email"],

            ticket["IssueType"],

            ticket["Message"],

            sentiment,

            issue_type,

            reply

        ])