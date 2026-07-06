from flask import Flask,request,jsonify
from config import Config
from database.database import db
from werkzeug.utils import secure_filename
from models.upload import Upload
import os
from worker.csv_worker import process_csv_task

app = Flask(__name__)
app.config.from_object(Config)


db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/uploads",methods=["POST"])
def upload_csv():
    if "file" not in request.files:
        return jsonify({"error":"No file uploaded"}),400
    file=request.files["file"]
    if file.filename=="":
        return jsonify({"error":"No file selected"}),400
    filename=secure_filename(file.filename)
    file_path=os.path.join(Config.UPLOAD_FOLDER,filename)
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    file.save(file_path)

    upload=Upload(file_name=filename,status="PENDING")
    db.session.add(upload)
    db.session.commit()

    process_csv_task.delay(upload.id,file_path)

    return jsonify({
        'upload_id':upload.id,
        'status':"PROCESSING"
    },202)

@app.route("/uploads/<int:upload_id>",methods=["GET"])
def get_upload_status(upload_id):
    upload=Upload.query.get(upload_id)
    if not upload:
        return jsonify({"error":"upload not found"}),404
    return jsonify({
        "upload_id":upload.id,
        "status":upload.status,
        "total_records":upload.total_records,
        "processed_records":upload.processed_records
    })

@app.route("/uploads",methods=["GET"])
def get_uploads():
    uploads=Upload.query.all()
    return jsonify([{
        "upload_id":u.id,
        "file_name":u.file_name,
        "status":u.status,
        "total_records":u.total_records,
        "processed_records":u.processed_records
    } for u in uploads])

if __name__ == '__main__':
    app.run(debug=True, port=5000)