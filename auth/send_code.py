import random
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from database.connect_database import execute_query

def get_random_code(email):
    random_code = str(random.randint(1000, 9999))
    verification_code_query = "INSERT INTO codes (code,email) VALUES( %s, %s)"
    execute_query(verification_code_query,(random_code,email))
    return random_code

def send_mail(receiver_email, body):
    sender_email = "sanjarbeksocial@gmail.com"
    password = "ajvd xsnx jowk hujh"

    subject = "Confirmation code"

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
    except Exception as e:
        print("Email error:", e)