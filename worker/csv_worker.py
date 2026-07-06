import os
import csv
from decimal import Decimal

from celery import Celery
from flask import Flask

from config import Config
from database.database import db
from models.upload import Upload
from models.employee import Employee

flask_app = Flask(__name__)
flask_app.config.from_object(Config)

db.init_app(flask_app)


celery_app = Celery(
    "csv_worker",
    broker=Config.REDIS_URL,
    backend=Config.REDIS_URL
)

celery_app.conf.update(
    broker_url=Config.REDIS_URL,
    result_backend=Config.REDIS_URL,
)


@celery_app.task(name="process_csv_task")
def process_csv_task(upload_id, file_path):

    with flask_app.app_context():


        upload = db.session.get(Upload, upload_id)

        if upload is None:
            return {"error": "Upload not found"}

        upload.status = "PROCESSING"
        db.session.commit()

        batch = []
        batch_size = 1000
        processed = 0

        try:
            with open(file_path, "r", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)

                for row in reader:

                    employee = Employee(
                        employee_id=row["employee_id"].strip(),
                        name=row["name"].strip(),
                        email=row["email"].strip(),
                        department=row["department"].strip(),
                        salary=Decimal(row["salary"]),
                        upload_id=upload_id,
                    )

                    batch.append(employee)
                    processed += 1

                    if len(batch) >= batch_size:
                        db.session.bulk_save_objects(batch)
                        db.session.commit()

                        upload.processed_records = processed
                        db.session.commit()

                        batch = []

                if batch:
                    db.session.bulk_save_objects(batch)
                    db.session.commit()

            upload.total_records = processed
            upload.processed_records = processed
            upload.status = "COMPLETED"
            db.session.commit()

            if os.path.exists(file_path):
                os.remove(file_path)
            print("completed")
            return {
                "status": "COMPLETED",
                "total_records": processed,
            }

        except Exception as e:
            db.session.rollback()

            upload.status = "FAILED"
            db.session.commit()

            return {
                "status": "FAILED",
                "error": str(e),
            }