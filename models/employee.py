from database.database import db
from datetime import datetime

class Employee(db.Model):
    __tablename__="employees"
    id=db.Column(db.Integer,primary_key=True)
    employee_id=db.Column(db.String(50),nullable=False)
    name=db.Column(db.String(150),nullable=False)
    email=db.Column(db.String(100),nullable=False)
    department=db.Column(db.String(100),nullable=False)
    salary=db.Column(db.Numeric(10,2),nullable=False)
    upload_id = db.Column(db.Integer, db.ForeignKey("uploads.id"), nullable=False)