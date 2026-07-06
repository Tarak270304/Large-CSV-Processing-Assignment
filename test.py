from flask import Flask
from config import Config
from database.database import db
from models.employee import Employee

app = Flask(__name__)
app.config.from_object(Config)

# Initialize DB
db.init_app(app)

def view_employees():
    with app.app_context():
        employees = Employee.query.all()

        if not employees:
            print("No employee records found.")
            return

        print("\n--- EMPLOYEE TABLE DATA ---\n")
        for emp in employees:
            print(f"ID: {emp.id}")
            print(f"Employee ID: {emp.employee_id}")
            print(f"Name: {emp.name}")
            print(f"Email: {emp.email}")
            print(f"Department: {emp.department}")
            print(f"Salary: {emp.salary}")
            print(f"Upload ID: {emp.upload_id}")
            print("-" * 30)

if __name__ == "__main__":
    view_employees()