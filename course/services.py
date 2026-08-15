import random
from django.core.mail import send_mail


def cod():
    return random.randint(100000,999999)

def send_email_cod(subject, message, from_email, to_email):
    send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=[to_email],
    )