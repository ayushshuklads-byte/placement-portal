from celery import Celery
from celery.schedules import crontab


celery = Celery(
    "placement_portal",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery.conf.timezone = "Asia/Kolkata"
celery.conf.enable_utc = True

#  SCHEDULE TASKS
celery.conf.beat_schedule = {

    
    "daily-reminder": {
        "task": "tasks.send_daily_reminder",
        "schedule": crontab(hour=12,minute=18),
    },

    "monthly-report": {
        "task": "tasks.generate_monthly_report",
        "schedule": crontab(day_of_month=25,hour=12,minute=18),
    }
}

import tasks