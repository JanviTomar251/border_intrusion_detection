import smtplib
from email.message import EmailMessage

def send_email(image_path):

    sender_email = "janvitomar707@gmail.com"

    sender_password = "zbjy diwb ikpa apul"

    receiver_email = "janvitomar707@gmail.com"

    msg = EmailMessage()

    msg['Subject'] = "Intrusion Alert"

    msg['From'] = sender_email

    msg['To'] = receiver_email

    msg.set_content(
        "Intruder detected in restricted zone"
    )

    # ATTACH IMAGE

    with open(image_path, 'rb') as f:

        file_data = f.read()

        file_name = f.name

    msg.add_attachment(
        file_data,
        maintype='image',
        subtype='jpeg',
        filename=file_name
    )

    # SEND EMAIL

    with smtplib.SMTP_SSL(
        'smtp.gmail.com',
        465
    ) as smtp:

        smtp.login(
            sender_email,
            sender_password
        )

        smtp.send_message(msg)

    print("EMAIL SENT SUCCESSFULLY")


# TEST EMAIL

send_email("dataset/train/images/weapon1.jpg")