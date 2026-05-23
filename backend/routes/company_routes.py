from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.decorators import role_required
from models import JobDrive, Company, Application, Placement
from extensions import db,cache
from datetime import datetime, timezone,date

company_bp = Blueprint("company", __name__)

# DASHBOARD
@company_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@role_required("company")

@cache.cached(timeout=60)
def company_dashboard():

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404
    if not company.is_approved:
        return {"error": "Your account is not approved yet"}, 403

    jobs = JobDrive.query.filter_by(company_id=company.company_id).all()

    total_jobs = len(jobs)
    active_jobs = len([j for j in jobs if j.is_active])
    pending_jobs = len([j for j in jobs if j.status != "Approved"])

    job_list = []

    for job in jobs:
        job_list.append({
            "job_id": job.job_id,
            "title": job.job_title,
            "status": job.status,
            "deadline": str(job.deadline)
        })

    return {
        "total_jobs": total_jobs,
        "active_jobs": active_jobs,
        "pending_jobs": pending_jobs,
        "jobs": job_list
    }



# CREATE JOB
@company_bp.route("/create-job", methods=["POST"])
@jwt_required()
@role_required("company")
def create_job():

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404

    if not company.is_approved:
        return {"error": "Company not approved"}, 403

    if not company.is_active:
        return {"error": "Company is deactivated"}, 403

    data = request.get_json()

    if not data:
        return {"error": "Invalid request"}, 400

    job_title = (data.get("job_title") or "").strip()
    job_description = (data.get("job_description") or "").strip()
    job_requirements = (data.get("job_requirements") or "").strip()
    salary = data.get("salary")
    job_location = (data.get("job_location") or "").strip()
    deadline_str = (data.get("deadline") or "").strip()

    if not job_title:
        return {"error": "Job title is required"}, 400

    if not job_description:
        return {"error": "Job description is required"}, 400

    if not job_location:
        return {"error": "Job location is required"}, 400

    if not deadline_str:
        return {"error": "Deadline is required"}, 400

    try:
        deadline = datetime.strptime(deadline_str, "%Y-%m-%d").date()
    except Exception:
        return {"error": "Invalid date format (YYYY-MM-DD)"}, 400

    if deadline < date.today():
        return {"error": "Deadline must be in the future"}, 400

    if salary:
        try:
            salary = float(salary)
            if salary < 0:
                return {"error": "Salary must be positive"}, 400
        except Exception:
            return {"error": "Invalid salary"}, 400

    try:
        job = JobDrive(
            job_title=job_title,
            job_description=job_description,
            job_requirements=job_requirements,
            salary=salary,
            job_location=job_location,
            deadline=deadline,
            status="Pending",
            company_id=company.company_id
        )

        db.session.add(job)
        db.session.commit()
        cache.clear()

        return {"message": "Job created successfully"}, 201

    except Exception:
        db.session.rollback()
        return {"error": "Failed to create job"}, 500


# UPDATE APPLICATION STATUS
@company_bp.route("/update-application/<int:application_id>", methods=["PUT"])
@jwt_required()
@role_required("company")
def update_application(application_id):

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404

    application = Application.query.get(application_id)

    if not application:
        return {"error": "Application not found"}, 404

    job = JobDrive.query.get(application.job_id)

    if job.company_id != company.company_id:
        return {"error": "Unauthorized"}, 403

    data = request.get_json()

    if not data:
        return {"error": "Invalid request"}, 400

    status = (data.get("status") or "").strip()

    allowed_status = ["Applied", "Shortlisted", "Selected", "Rejected"]

    if status not in allowed_status:
        return {"error": "Invalid status"}, 400

    application.application_status = status

    if status == "Selected":

        existing = Placement.query.filter_by(
            student_id=application.student_id,
            job_id=job.job_id
        ).first()

        if not existing:
            placement = Placement(
                student_id=application.student_id,
                company_id=company.company_id,
                job_id=job.job_id,
                placement_date=datetime.now(timezone.utc),
                salary_package=job.salary
            )

            db.session.add(placement)

    db.session.commit()
    cache.clear()

    return {"message": "Application status updated"}



#  GET JOB + APPLICATIONS
@company_bp.route("/job/<int:job_id>", methods=["GET"])
@jwt_required()
@role_required("company")
def get_job_with_applications(job_id):

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404

    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    if job.company_id != company.company_id:
        return {"error": "Unauthorized"}, 403

    applications = Application.query.filter_by(job_id=job_id).all()

    return {
        "job": {
            "job_id": job.job_id,
            "job_title": job.job_title,
            "job_description": job.job_description,
            "job_requirements": job.job_requirements,
            "job_location": job.job_location,
            "salary": job.salary,
            "deadline": str(job.deadline),
            "status": job.status
        },
        "applications": [
            {
                "application_id": app.application_id,
                "student_name": app.student.student_name,
                "email": app.student.user.email,
                "resume": app.student.resume,
                "status": app.application_status
            }
            for app in applications
        ]
    }


#  UPDATE JOB
@company_bp.route("/job/<int:job_id>", methods=["PUT"])
@jwt_required()
@role_required("company")
def update_job(job_id):

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    if job.company_id != company.company_id:
        return {"error": "Unauthorized"}, 403

    data = request.get_json()

    job.job_title = data.get("job_title", job.job_title)
    job.job_description = data.get("job_description", job.job_description)
    job.job_requirements = data.get("job_requirements", job.job_requirements)
    job.job_location = data.get("job_location", job.job_location)
    job.salary = data.get("Salary", job.salary)

    if data.get("deadline"):
        job.deadline = datetime.strptime(data.get("deadline"), "%Y-%m-%d")

    db.session.commit()
    cache.clear()

    return {"message": "Job updated successfully"}


#  CLOSE JOB
@company_bp.route("/job/<int:job_id>/close", methods=["PUT"])
@jwt_required()
@role_required("company")
def close_job(job_id):

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    job = JobDrive.query.get(job_id)

    if not job:
        return {"error": "Job not found"}, 404

    if job.company_id != company.company_id:
        return {"error": "Unauthorized"}, 403

    job.is_active = False
    job.status = "Closed"

    db.session.commit()
    cache.clear()

    return {"message": "Job closed successfully"}


@company_bp.route("/profile", methods=["GET"])
@jwt_required()
@role_required("company")
def get_company_profile():

    user_id = int(get_jwt_identity())

    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404

    return {
        "company_name": company.company_name,
        "location": company.location,
        "description": company.company_description
    }


# UPDATE PROFILE
@company_bp.route("/profile", methods=["PUT"])
@jwt_required()
@role_required("company")
def update_company_profile():

    user_id = int(get_jwt_identity())
    company = Company.query.filter_by(user_id=user_id).first()

    if not company:
        return {"error": "Company not found"}, 404

    data = request.get_json()

    company.company_name = data.get("name", company.company_name)
    company.location = data.get("location", company.location)
    company.description = data.get("description", company.description)

    db.session.commit()
    cache.clear()

    return {"message": "Profile updated successfully"}