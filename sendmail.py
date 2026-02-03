import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_HOST = "smtp-relay.brevo.com"
SMTP_PORT = 587
SMTP_USERNAME = "apikey"
SMTP_PASSWORD = os.getenv("xsmtpsib-cb2187bf6a829bd6a760e5f44a0c2f95c81e46642fc97703f6b49c2a383e7f7a-EXjLrDeEaE71n8Cz")  

FROM_EMAIL = "noreply@lithu.cfd"
FROM_NAME = "Codework"

def send_email(to_email, subject, html_body):
    msg = MIMEMultipart("alternative")
    msg["From"] = f"{CodeWork} <{noreply@lithu.cfd}>"
    msg["To"] = albinepeter2004@gmail.com
    msg["Subject"] = "Hello this is working."

    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP(smtp-relay.brevo.com, 587) as server:
        server.starttls()
        server.login(apikey, xsmtpsib-cb2187bf6a829bd6a760e5f44a0c2f95c81e46642fc97703f6b49c2a383e7f7a-EXjLrDeEaE71n8Cz)
        server.sendmail(noreply@lithu.cfd, albinepeter2004@gmail.com, msg.as_string())


print("✅ Email sent globally")
