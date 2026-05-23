import sys
import os
import csv


sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from celery_app import celery
from extensions import db



@celery.task
def export_applications(student_id):

    from app import app  

    with app.app_context():
        from models import JobDrive, Application

        print("📄 CSV EXPORT STARTED")

        applications = Application.query.filter_by(student_id=student_id).all()

        filename = f"applications_{student_id}.csv"
        filepath = os.path.join("exports", filename)

        os.makedirs("exports", exist_ok=True)

        with open(filepath, mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["Job Title", "Status", "Applied Date"])

            for application in applications:
                job = db.session.get(JobDrive, application.job_id)

                if job:
                    writer.writerow([
                        job.job_title,
                        application.application_status,
                        str(application.applied_date)
                    ])

        print(f"CSV GENERATED: {filepath}")
        return filepath



@celery.task
def send_daily_reminder():

    from app import app  

    with app.app_context():
        from models import JobDrive

        print(" DAILY TASK RUNNING")

        jobs = JobDrive.query.all()

        for job in jobs:
            print(f"Reminder: {job.job_title}")



@celery.task
def generate_monthly_report():

    from app import app 

    with app.app_context():
        from models import JobDrive, Application

        print("📊 MONTHLY REPORT RUNNING")

        total_jobs = JobDrive.query.count()
        total_apps = Application.query.count()

        print(f"📊 Jobs: {total_jobs}, Applications: {total_apps}")