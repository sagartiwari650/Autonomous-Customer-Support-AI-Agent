import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from app.config import (
    EMAIL_ADDRESS,
    EMAIL_APP_PASSWORD,
)


class EmailService:

    @staticmethod
    def send_email(

        recipient: str,

        subject: str,

        body: str,

    ):

        try:

            message = MIMEMultipart()

            message["From"] = EMAIL_ADDRESS
            message["To"] = recipient
            message["Subject"] = subject

            message.attach(
                MIMEText(
                    body,
                    "plain"
                )
            )

            with smtplib.SMTP(
                "smtp.gmail.com",
                587
            ) as server:

                server.starttls()

                server.login(
                    EMAIL_ADDRESS,
                    EMAIL_APP_PASSWORD
                )

                server.sendmail(
                    EMAIL_ADDRESS,
                    recipient,
                    message.as_string()
                )

            return {
                "status": "success",
                "message": f"Email sent to {recipient}"
            }

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }