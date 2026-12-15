from datetime import timedelta

from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone

from config import settings
from mailing.models import Mailing, MailingAttempts


PERIODICITY = {
    Mailing.DAILY: timedelta(days=1),
    Mailing.WEEKLY: timedelta(weeks=1),
    Mailing.MONTHLY: timedelta(days=30),
    Mailing.YEARLY: timedelta(days=365),
}


from django.core.mail import EmailMessage


@shared_task
def send_due_mailings():
    now = timezone.localtime()

    mailings = Mailing.objects.filter(
        status=Mailing.STARTED,
        next_send_time__lte=now,
    )

    for mailing in mailings:
        message = mailing.message
        for client in mailing.client.all():
            email = EmailMessage(
                subject=message.subject,
                body=message.message,
                from_email=settings.EMAIL_HOST_USER,
                to=[client.email],
            )
            try:
                if message.attachment:
                    email.attach_file(message.attachment.path)
                email.send(fail_silently=False)
                MailingAttempts.objects.create(
                    mailing=mailing,
                    status=MailingAttempts.SUCCESS,
                    server_response="Письмо отправлено успешно",
                    last_attempt_time=now,
                )
            except Exception as e:
                MailingAttempts.objects.create(
                    mailing=mailing,
                    status=MailingAttempts.FAIL,
                    server_response=str(e)[:150],
                    last_attempt_time=now,
                )

        mailing.next_send_time = now + PERIODICITY.get(mailing.regularity, timedelta(days=1))
        mailing.save()