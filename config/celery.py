
import os

from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")

app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.beat_schedule = {
    "send-due-mailings": {
        "task": "mailing.tasks.send_due_mailings",
        "schedule": crontab(minute="*/1"),  # каждую минуту, для теста
    },
}