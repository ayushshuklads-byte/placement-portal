from flask import Blueprint,request
from flask_jwt_extended import jwt_required
from extensions import db,cache
from models import Company,JobDrive,Student,Application
from utils.decorators import role_required
from datetime import date

admin_bp = Blueprint("admin", __name__)



@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@role_required("admin")


@cache.cached(timeout=60)
def admin_dashboard():

    #  Students
    total_students = Student.query.count()
    active_students = Student.query.filter_by(is_active=True).count()
    inactive_students = Student.query.filter_by(is_active=False).count()

    # Companies
    total_companies = Company.query.count()
    approved_companies = Company.query.filter_by(is_approved=True).count()
    pending_companies = Company.query.filter_by(is_approved=False).count()

    today = date.today()
    total_jobs = JobDrive.query.count()
    approved_jobs = JobDrive.query.filter(
    JobDrive.status == "Approved",
    JobDrive.deadline >= today,
    JobDrive.is_active == True
).count()
    pending_jobs = JobDrive.query.filter(
    JobDrive.status == "Pending",
    JobDrive.deadline >= today,
    JobDrive.is_active == True
).count()

    #  Applications
    total_applications = Application.query.count()

    return {
        "students": {
            "total": total_students,
            "active": active_students,
            "inactive": inactive_students
        },
        "companies": {
            "total": total_companies,
            "approved": approved_companies,
            "pending": pending_companies
        },
        "jobs": {
            "total": total_jobs,
            "approved": approved_jobs,
            "pending": pending_jobs
        },
        "applications": {
            "total": total_applications
        }
    }


@admin_bp.route("/approve-company/<int:company_id>", methods=["PUT"])
@jwt_required()
@role_required("admin")
def approve_company(company_id):
    company = Company.query.get(company_id)

    if not company:
        return {"error": "Company not found"}, 404

    company.is_approved = True
    db.session.commit()

    return {"message": "Company approved successfully"}

@admin_bp.route("/approve-job/<int:job_id>", methods=["PUT"])
@jwt_required()
@role_required("admin")
def approve_job(job_id):
    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    job.status = "Approved"
    db.session.commit()
    cache.clear()

    return {"message": "Job approved successfully"}

@admin_bp.route("/search-companies", methods=["GET"])
@jwt_required()
@role_required("admin")
def search_companies():
    name = request.args.get("name")

    query = Company.query

    if name:
        query = query.filter(Company.company_name.ilike(f"%{name}%"))

    companies = query.all()

    result = []

    for c in companies:
        result.append({
            "company_id": c.company_id,
            "company_name": c.company_name,
            "location": c.location,
            "approved": c.is_approved
        })

    return result

@admin_bp.route("/search-students", methods=["GET"])
@jwt_required()
@role_required("admin")
def search_students():
    name = request.args.get("name")

    query = Student.query

    if name:
        query = query.filter(Student.student_name.ilike(f"%{name}%"))

    students = query.all()

    result = []

    for s in students:
        result.append({
            "student_id": s.student_id,
            "name": s.student_name,
            "college": s.college_name,
            "cgpa": s.cgpa
        })

    return result

@admin_bp.route("/deactivate-student/<int:student_id>", methods=["PUT"])
@jwt_required()
@role_required("admin")
def deactivate_student(student_id):
    student = Student.query.get(student_id)

    if not student:
        return {"error": "Student not found"}, 404

    student.is_active = False
    student.user.is_active = False
    db.session.commit()
    cache.clear()

    return {"message": "Student deactivated"}

@admin_bp.route("/deactivate-company/<int:company_id>", methods=["PUT"])
@jwt_required()
@role_required("admin")
def deactivate_company(company_id):
    company = Company.query.get(company_id)

    if not company:
        return {"error": "Company not found"}, 404

    company.is_active = False
    company.user.is_active = False
    db.session.commit()
    cache.clear()

    return {"message": "Company deactivated"}


@admin_bp.route("/students", methods=["GET"])
@jwt_required()
@role_required("admin")
def get_all_students():

    students = Student.query.all()

    result = []

    for s in students:
        result.append({
            "student_id": s.student_id,
            "name": s.student_name,
            "email": s.user.email,
            "is_active": s.is_active
        })

    return result

@admin_bp.route("/student/<int:student_id>/toggle", methods=["PUT"])
@jwt_required()
@role_required("admin")
def toggle_student(student_id):

    student = Student.query.get(student_id)

    if not student:
        return {"error": "Student not found"}, 404

    student.is_active = not student.is_active
    student.user.is_active = student.is_active

    db.session.commit()
    cache.clear()

    return {"message": "Student status updated"}

@admin_bp.route("/companies", methods=["GET"])
@jwt_required()
@role_required("admin")
def get_all_companies():

    companies = Company.query.all()

    result = []

    for c in companies:
        result.append({
            "company_id": c.company_id,
            "company_name": c.company_name,
            "location": c.location,
            "approved": c.is_approved,
            "is_active": c.is_active
        })

    return result

@admin_bp.route("/company/<int:company_id>/toggle", methods=["PUT"])
@jwt_required()
@role_required("admin")
def toggle_company(company_id):

    company = Company.query.get(company_id)

    if not company:
        return {"error": "Company not found"}, 404

    company.is_active = not company.is_active
    company.user.is_active = company.is_active

    db.session.commit()
    cache.clear()

    return {"message": "Company status updated"}

@admin_bp.route("/jobs", methods=["GET"])
@jwt_required()
@role_required("admin")
def get_all_jobs():

    today = date.today()

    jobs = JobDrive.query.filter(
    JobDrive.deadline >= today,      
    JobDrive.is_active == True ).all()

    result = []

    for j in jobs:
        result.append({
            "job_id": j.job_id,
            "job_title": j.job_title,
            "company_name": j.company.company_name,
            "status": j.status
        })

    return result


@admin_bp.route("/job/<int:job_id>", methods=["GET"])
@jwt_required()
@role_required("admin")
def admin_job_detail(job_id):

    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    applications = Application.query.filter_by(job_id=job_id).all()

    return {
        "job": {
            "job_id": job.job_id,
            "job_title": job.job_title,
            "company_name": job.company.company_name,
            "job_location": job.job_location,
            "Salary": job.salary,
            "deadline": str(job.deadline),
            "job_description": job.job_description
        },
        "applications": [
            {
                "application_id": app.application_id,
                "student_name": app.student.student_name,
                "status": app.application_status
            }
            for app in applications
        ]
    }