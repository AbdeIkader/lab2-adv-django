import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mycacheproject.settings")

app = Celery("mycacheproject")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks()

app.conf.beat_schedule = {
    "print-hello-every-3-minutes": {
        "task": "app.tasks.print_hello", 
        "schedule": 60.0,  
        "args": (),
    },
}

@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
