import smtplib
import os
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_HOST = "smtp-relay.brevo.com"
SMTP_PORT = 587
SMTP_USERNAME = "apikey"
SMTP_PASSWORD = os.getenv("xsmtpsib-cb2187bf6a829bd6a760e5f44a0c2f95c81e46642fc97703f6b49c2a383e7f7a-gxbx9EWFOEVcy16O")

FROM_EMAIL = "noreply@lithu.cfd"
FROM_NAME = "CodeWork"

HTML_BODY = """
<h3>Hello </h3>
<p>This email was sent globally using Python.</p>
"""

recipients = [
    "albinepeter2004@gmail.com",
    "albinepeter2619@gmail.com",
    "zeusmg2619@gmail.com",
    "helloaws820@gmail.com"
]
def send_emails():
    try:
        server = smtplib.SMTP("smtp-relay.brevo.com", 587)
        
        server.starttls()
        server.login("apikey", "xsmtpsib-cb2187bf6a829bd6a760e5f44a0c2f95c81e46642fc97703f6b49c2a383e7f7a-gxbx9EWFOEVcy16O" )




        for email in recipients:
            msg = MIMEMultipart("alternative")
            msg["From"] = f"{FROM_NAME} <{FROM_EMAIL}>"
            msg["To"] = email
            msg["Subject"] = SUBJECT

            msg.attach(MIMEText(HTML_BODY, "html"))

            server.sendmail ( FROM_EMAIL , email, msg.as_string() ) 
            print(f"✅ Email sent to {email}")

            time.sleep(2)

        server.quit()
        print("🎉 All emails sent successfully")

    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    send_emails()
