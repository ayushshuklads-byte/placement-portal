from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.decorators import role_required
from models import JobDrive, Application, Student,Company
from extensions import db,cache
from datetime import datetime,date
import os
from werkzeug.utils import secure_filename


from tasks import export_applications

student_bp = Blueprint("student", __name__)

@student_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@role_required("student")
@cache.cached(timeout=60)
def student_dashboard():
    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return {"error": "Student not found"}, 404

    applications = Application.query.filter_by(student_id=student.student_id).all()

    total = len(applications)
    shortlisted = len([a for a in applications if a.application_status == "Shortlisted"])
    selected = len([a for a in applications if a.application_status == "Selected"])
    rejected = len([a for a in applications if a.application_status == "Rejected"])

    return {
        "total_applications": total,
        "shortlisted": shortlisted,
        "selected": selected,
        "rejected": rejected
    }


@student_bp.route("/jobs", methods=["GET"])
@jwt_required()
@role_required("student")
def view_jobs():

    title = request.args.get("title")
    location = request.args.get("location")

    user_id = int(get_jwt_identity())
    student = Student.query.filter_by(user_id=user_id).first()

    today = date.today()

    query = JobDrive.query.filter(
        JobDrive.status == "Approved",
        JobDrive.is_active == True,
        JobDrive.deadline >= today
    )

    if title:
        query = query.filter(JobDrive.job_title.ilike(f"%{title}%"))

    if location:
        query = query.filter(JobDrive.job_location.ilike(f"%{location}%"))

    jobs = query.all()

    result = []

    for job in jobs:

        application = Application.query.filter_by(
            student_id=student.student_id,
            job_id=job.job_id
        ).first()

        result.append({
            "job_id": job.job_id,
            "job_title": job.job_title,
            "company_name": job.company.company_name,
            "location": job.job_location,
            "salary": job.salary,
            "deadline": str(job.deadline),
            "application_status": application.application_status if application else None
        })

    return jsonify(result)

@student_bp.route("/apply/<int:job_id>", methods=["POST"])
@jwt_required()
@role_required("student")
def apply_job(job_id):
    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return {"error": "Student not found"}, 404
    if not student.is_active:
        return {"error": "Student is deactivated"}, 403

    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    if job.status != "Approved":
        return {"error": "Job not approved"}, 403

    # prevent duplicate apply
    existing = Application.query.filter_by(
        student_id=student.student_id,
        job_id=job_id
    ).first()

    if existing:
        return {"error": "Already applied"}, 400

    application = Application(
        student_id=student.student_id,
        job_id=job_id,
        applied_date=datetime.utcnow()
    )

    db.session.add(application)
    db.session.commit()
    cache.clear()

    return {"message": "Applied successfully"}

@student_bp.route("/applications", methods=["GET"])
@jwt_required()
@role_required("student")
def view_applications():
    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return {"error": "Student not found"}, 404

    applications = Application.query.filter_by(student_id=student.student_id).all()

    result = []

    for app in applications:
        job = JobDrive.query.get(app.job_id)
        company = Company.query.filter_by(company_id = job.company_id).first()

        result.append({
            "application_id": app.application_id,
            "job_title": job.job_title,
            "status": app.application_status,
            "applied_date": str(app.applied_date),
            "company_name": company.company_name
        })

    return jsonify(result)



@student_bp.route("/profile", methods=["GET"])
@jwt_required()
@role_required("student")
def get_profile():

    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    return {
        "name": student.student_name,
        "email": student.user.email,
        "course": student.student_course,
        "cgpa": student.cgpa
    }



@student_bp.route("/profile", methods=["PUT"])
@jwt_required()
@role_required("student")
def update_profile():

    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    data = request.get_json()

    student.student_name = data.get("name", student.student_name)
    student.student_course = data.get("course", student.student_course)
    student.cgpa = data.get("cgpa", student.cgpa)

    db.session.commit()
    cache.clear()

    return {"message": "Profile updated successfully"}


@student_bp.route("/export", methods=["POST"])
@jwt_required()
@role_required("student")
def export_data():

    user_id = int(get_jwt_identity())

    student = Student.query.filter_by(user_id=user_id).first()

    task = export_applications.delay(student.student_id)

    return {
        "message": "Export started",
        "task_id": task.id,
        "filename": f"applications_{student.student_id}.csv"
    }


@student_bp.route("/upload-resume", methods=["POST"])
@jwt_required()
@role_required("student")
def upload_resume():

    user_id = int(get_jwt_identity())
    student = Student.query.filter_by(user_id=user_id).first()

    if "file" not in request.files:
        return {"error": "No file uploaded"}, 400

    file = request.files["file"]

    filename = secure_filename(file.filename)

    os.makedirs("uploads", exist_ok=True)

    filepath = os.path.join("uploads", filename)
    file.save(filepath)

    student.resume = filepath
    db.session.commit()

    return {"message": "Resume uploaded successfully"}