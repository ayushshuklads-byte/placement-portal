from flask import Flask,render_template,request,jsonify
from config import Config
from extensions import db, jwt,cache
from flask_jwt_extended import create_access_token,jwt_required, get_jwt_identity, get_jwt
from werkzeug.security import generate_password_hash, check_password_hash
from models import User, Student, Company, JobDrive, Application, Placement
from datetime import datetime,timezone
from flask_cors import CORS
from flask_caching import Cache
import os
from werkzeug.utils import secure_filename
from flask import send_from_directory



from routes.admin_routes import admin_bp
from routes.company_routes import company_bp
from routes.student_routes import student_bp



app = Flask(__name__)
CORS(
    app,
    resources={r"/*": {"origins": "*"}},
    supports_credentials=True
)
cache.init_app(app, config={
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_URL": "redis://localhost:6379/1"
})
# ___Register Bluprint__
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(company_bp, url_prefix = "/company")
app.register_blueprint(student_bp, url_prefix = "/student")

# -------

app.config.from_object(Config)

db.init_app(app)
jwt.init_app(app)

with app.app_context():
    db.create_all()

    # check if admin exists
    admin = User.query.filter_by(role="admin").first()

    if not admin:
        admin_user = User(
            email="admin@portal.com",
            password=generate_password_hash("admin123"),
            role="admin",
            created_at= datetime.now(timezone.utc)
        )

        db.session.add(admin_user)
        db.session.commit()


       


@app.route("/")
def home():
    admin = User.query.filter_by(role="admin").first()
    return "Placement Portal API Running"

@app.route("/uploads/<filename>")
def get_resume(filename):
    return send_from_directory("uploads", filename)
    
@app.route("/register/company", methods=["POST"])
def register_company():

    data = request.get_json()

    if not data:
        return {"error": "Invalid request"}, 400

    email = (data.get("email") or "").strip()
    password = (data.get("password") or "").strip()
    company_name = (data.get("company_name") or "").strip()
    mobile = (data.get("mobile_number") or "").strip()
    location = (data.get("location") or "").strip()
    description = (data.get("description") or "").strip()

    if not email:
        return {"error": "Email is required"}, 400
    if not password:
        return {"error": "Password is required"}, 400
    if not company_name:
        return {"error": "Company name is required"}, 400
    if not mobile:
        return {"error": "Mobile number is required"}, 400

    if not mobile.isdigit() or len(mobile) != 10:
        return {"error": "Mobile must be 10 digits"}, 400

    if "@" not in email:
        return {"error": "Invalid email"}, 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return {"error": "Email already exists"}, 400

    try:
        hashed_password = generate_password_hash(password)

        new_user = User(
            email=email,
            password=hashed_password,
            role="company"
        )

        db.session.add(new_user)
        db.session.flush()

        company = Company(
            company_name=company_name,
            mobile_number=mobile,
            location=location,
            company_description=description,
            user_id=new_user.user_id
        )

        db.session.add(company)
        db.session.commit()

        return {"message": "Company registered successfully"}, 201

    except Exception:
        db.session.rollback()
        return {"error": "Registration failed"}, 500

@app.route("/register/student", methods=["POST"])
def register_student():

    data = request.form
    file = request.files.get("file")

    email = (data.get("email") or "").strip()
    password = (data.get("password") or "").strip()
    name = (data.get("student_name") or "").strip()
    mobile = (data.get("mobile_number") or "").strip()
    college = (data.get("college_name") or "").strip()
    course = (data.get("course") or "").strip()
    cgpa = (data.get("cgpa") or "").strip()
    skills = (data.get("skills") or "").strip()
    grad_year = (data.get("grad_year") or "").strip()

    if not email:
        return {"error": "Email is required"}, 400
    if not password:
        return {"error": "Password is required"}, 400
    if not name:
        return {"error": "Name is required"}, 400
    if not mobile:
        return {"error": "Mobile number is required"}, 400

    if not mobile.isdigit() or len(mobile) != 10:
        return {"error": "Mobile must be 10 digits"}, 400

    if "@" not in email:
        return {"error": "Invalid email"}, 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return {"error": "Email already exists"}, 400

    try:
        hashed_password = generate_password_hash(password)

        new_user = User(
            email=email,
            password=hashed_password,
            role="student"
        )

        db.session.add(new_user)
        db.session.flush()

        resume_path = None
        if file:
            os.makedirs("uploads", exist_ok=True)
            filename = secure_filename(file.filename)
            filepath = os.path.join("uploads", filename)
            file.save(filepath)
            resume_path = filepath

        student = Student(
            student_name=name,
            mobile_number=mobile,
            college_name=college,
            student_course=course,
            graduation_year=grad_year,
            skills=skills,
            cgpa=cgpa,
            resume=resume_path,
            user_id=new_user.user_id
        )

        db.session.add(student)
        db.session.commit()

        return {"message": "Student registered successfully"}, 201

    except Exception:
        db.session.rollback()
        return {"error": "Registration failed"}, 500

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    # find user
    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({"error": "User not found"}), 404
    if not user.is_active:
        return jsonify({"error": "Account is deactivated"}), 403

    # check password
    if not check_password_hash(user.password, password):
        return jsonify({"error": "Invalid password"}), 401

    # create token with role
    token = create_access_token(
        identity=str(user.user_id),
        additional_claims={"role": user.role}
    )

    response = {
    "message": "Login successful",
    "token": token,
    "role": user.role
}

# extra info for company
    if user.role == "company":
        company = Company.query.filter_by(user_id=user.user_id).first()
        response["approved"] = company.is_approved

    return jsonify(response), 200

@app.route("/job/<int:job_id>/applications", methods=["GET"])
@jwt_required()
def get_job_applications(job_id):
    apps = Application.query.filter_by(job_id=job_id).all()

    result = []

    for app in apps:
        student = Student.query.get(app.student_id)

        result.append({
            "student_name": student.student_name,
            "status": app.application_status
        })

    return result

@app.route("/download/<filename>")
def download_file(filename):
    return send_from_directory("exports", filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)