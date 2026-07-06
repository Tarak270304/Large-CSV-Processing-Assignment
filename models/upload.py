from database.database import db
from datetime import datetime

class Upload(db.Model):
    __tablename__="uploads"
    id=db.Column(db.Integer,primary_key=True)
    file_name=db.Column(db.String(255),nullable=False)
    status=db.Column(db.String(25),nullable=False,default="PENDING")
    total_records=db.Column(db.Integer,default=0)
    processed_records=db.Column(db.Integer,default=0)
    uploaded_at=db.Column(db.DateTime,default=datetime.utcnow)