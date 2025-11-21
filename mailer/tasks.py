from celery import shared_task
#from django.core.mail import send_mail
from django.core.mail import EmailMessage

@shared_task
def sendEmailTask(subject, html_content, to_email):
    email = EmailMessage(
        subject=subject,
        body=html_content,
        from_email='davitorandre@gmail.com',
        to=[to_email],
        #fail_silently=False
    )
    email.content_subtype = "html"
    email.send()
    #return f'Email sent sucefully!'