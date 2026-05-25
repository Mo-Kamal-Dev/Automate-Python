# Import smtplib for sending emails via SMTP
import smtplib
import os

# Import MIMEText for creating text-based email messages
from email.mime.text import MIMEText

# Define function for sending email with subject, body, recipients,and credentials
def send_email(subject, body, to_email, from_email, password):
    # Create a MIMEText object with the email body
    msg = MIMEText(body)

    msg['Subject'] = subject

    msg['From'] = from_email

    msg['To'] = to_email

# Use SMTP_SSL for secure connection to Gmail's server on port 465
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:

        server.login(from_email, password)

        server.sendmail(from_email, to_email, msg.as_string())

    print("Email sent!")    

if __name__ == "__main__":

    send_email("Daily To Do", "Don't forget: Meeting at 10 AM","naderwadoor86@gmail.com", "mo.kamal.learn@gmail.com", os.environ['EMAIL_PW'])

12e
