
import smtplib
from email.message import EmailMessage


SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "atulgadakh1998@gmail.com"
SENDER_PASSWORD = "zryn acof ucdk xspt"
ADMIN_EMAIL = "atulgadakh1998@gmail.com"


def send_lead_notification(lead_data):

    message = EmailMessage()

    message["Subject"] = "New Lead Received"
    message["From"] = SENDER_EMAIL
    message["To"] = ADMIN_EMAIL

    message.set_content(f"""
New Lead Received!

Name: {lead_data.full_name}
Email: {lead_data.email}
Phone: {lead_data.phone}
Company: {lead_data.company_name}
Requirement: {lead_data.requirement}
""")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(message)

        return True

    except Exception as e:
        print("Email Error:", e)
        return False
