# app/tasks.py
from celery import shared_task
import time
from django.utils import timezone

@shared_task
def heavy_task_1():
    print("Heavy Task 1 started...")
    time.sleep(10)  # simulate heavy processing
    print("Heavy Task 1 finished!")
    return "Task 1 Done"


@shared_task
def heavy_task_2(n):
    print(f"Heavy Task 2 started with n={n}...")
    time.sleep(5)
    total = sum(range(n))
    print("Heavy Task 2 finished!")
    return total

@shared_task
def print_hello():
    print("Hello from scheduled task!")


@shared_task
def print_time():
    now = timezone.now()
    print(f"Current time from Celery Beat: {now}")


@shared_task
def send_report():
    print("Simulate sending daily report email...")
