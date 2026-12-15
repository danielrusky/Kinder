import smtplib
from datetime import datetime, timedelta

import pytz
from apscheduler.schedulers.background import BackgroundScheduler
from django.conf import settings
from django.core.mail import send_mail

from mailing.models import Mailing, MailingAttempts


import logging

from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from .models import Mailing, MailingAttempts

logger = logging.getLogger(__name__)


def send_mailing(mailing: Mailing) -> MailingAttempts:
    """Отправляет одно сообщение всем клиентам рассылки и пишет попытку в БД."""
    clients = mailing.clients.all()          # если у тебя many-to-many на Client
    message = mailing.message

    to_emails = [c.email for c in clients]   # проверь имя поля email в Client
    recipient_count = len(to_emails)

    try:
        sent = send_mail(
            subject=message.subject,          # проверь имена полей Message
            message=message.body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=to_emails,
            fail_silently=False,
        )
        status = MailingAttempts.Status.SUCCESS if sent else MailingAttempts.Status.FAILED
        server_response = f"отправлено {sent} писем"
    except Exception as e:
        status = MailingAttempts.Status.FAILED
        server_response = str(e)
        logger.exception("Ошибка отправки рассылки %s: %s", mailing.pk, e)

    attempt = MailingAttempts.objects.create(
        mailing=mailing,
        status=status,
        server_response=server_response,
        recipients_count=recipient_count,
    )
    # после первой успешной отправки переводим рассылку в «запущена»
    if status == MailingAttempts.Status.SUCCESS and mailing.status != Mailing.Status.STARTED:
        mailing.status = Mailing.Status.STARTED
        mailing.save(update_fields=["status"])

    return attempt


# def send_mailing():
#     zone = pytz.timezone(settings.TIME_ZONE)
#     current_datetime = datetime.now(zone)
#     print(f'локальное время: {current_datetime}\nзона: {zone}')
#     mailings = Mailing.objects.filter(next_send_time__lte=current_datetime,
#                                       status__in=[Mailing.STARTED, Mailing.CREATED])
#     print(f'Количество рассылок для отправки: {mailings.count()}')
#
#     for mailing in mailings:
#         print(f'Рассылка ID: {mailing.id}, next_send_time: {mailing.next_send_time}')
#         mailing.status = Mailing.STARTED
#         clients = mailing.client.all()
#         try:
#             server_response = send_mail(
#                 subject=mailing.message.subject,
#                 message=mailing.message.message,
#                 from_email=settings.EMAIL_HOST_USER,
#                 recipient_list=[client.email for client in clients],
#                 fail_silently=False,
#             )
#             print(mailing.next_send_time)
#             print(server_response)
#             MailingAttempts.objects.create(last_attempt_time=mailing.next_send_time,
#                                            status=MailingAttempts.SUCCESS,
#                                            server_response=server_response,
#                                            mailing=mailing, )
#         except smtplib.SMTPException as e:
#             MailingAttempts.objects.create(last_attempt_time=mailing.next_send_time,
#                                            status=MailingAttempts.FAIL,
#                                            server_response=str(e),
#                                            mailing=mailing,
#                                            )
#
#         if mailing.regularity == 'daily':
#             mailing.next_send_time += timedelta(days=1)
#         elif mailing.regularity == 'weekly':
#             mailing.next_send_time += timedelta(weeks=1)
#         elif mailing.regularity == 'monthly':
#             mailing.next_send_time += timedelta(days=30)
#         mailing.save()
#         print(f'Обновленное next_send_time для рассылки ID: {mailing.id}: {mailing.next_send_time}')


def start_scheduler():
    print('Starting scheduler...')
    scheduler = BackgroundScheduler()
    scheduler.add_job(send_mailing, 'interval', seconds=10)

    if not scheduler.running:
        scheduler.start()

    print('Scheduler started')