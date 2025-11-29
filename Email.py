import smtplib as smtp
import ssl
from email.message import EmailMessage

def send_email(sender_email, receiver_email, subject, body, smtp_server, port, login, password):
    # Create the email message
    msg = EmailMessage()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.set_content(body)

    # Create a secure SSL context
    context = ssl.create_default_context()

    try:
        # Connect to the SMTP server and send the email
        with smtp.SMTP(smtp_server, port) as server:
            server.starttls(context=context)  # Upgrade the connection to a secure encrypted SSL/TLS connection
            server.login(login, password)
            server.send_message(msg)
        print("Email sent successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")
# Example usage
if __name__ == "_main_":
    send_email(
        sender_email= input("Enter sender email: "),
        receiver_email= input("Enter receiver email: "),
        subject="Test Email from Python",
        body="This is a test email sent from a Python script.",
        smtp_server="smtp.gmail.com",
        port=587,
        login= input("Enter email login: "),
        password= input("Enter email password: ")
    )