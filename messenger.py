from dotenv import load_dotenv
import requests
import os
import resend
from email.message import EmailMessage
load_dotenv(override=True)

resend.api_key = os.getenv("RESEND_API_KEY_K2")
EMAIL_ADDRESS_FROM = os.getenv("EMAIL_ADDRESS_FROM")
EMAIL_ADDRESS_TO = os.getenv("EMAIL_ADDRESS_TO")

def send_email(subject, text_body, html_body):
    try:
        response = resend.Emails.send({
            "from": EMAIL_ADDRESS_FROM,  # Replace with your verified domain
            "to": [EMAIL_ADDRESS_TO],
            "subject": subject,
            "text": text_body,
            "html": html_body,
        })

        print("Email sent:", response)
        return response

    except Exception as e:
        print("Error sending email:", e)
        raise
    


pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

def push(message):
    print(f"Push: {message}")
    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    requests.post(pushover_url, data=payload)

