import yagmail

from config import Config


def send_email(attachments):

    yag = yagmail.SMTP(
        user=Config.SENDER_EMAIL,
        password=Config.SENDER_PASSWORD
    )

    yag.send(
        to=Config.RECIPIENT_EMAIL,

        subject="Processed Logo Output Results",

        contents="""
        Your processed logo outputs are attached.
        """,

        attachments=attachments
    )

    print("Email sent successfully")