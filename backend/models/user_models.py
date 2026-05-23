from extensions import db
from datetime import datetime


class User(db.Model):
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # student / company / admin

    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default= datetime.utcnow)

    # relationships
    student = db.relationship('Student', back_populates='user', uselist=False, cascade="all, delete")
    company = db.relationship('Company', back_populates='user', uselist=False, cascade="all, delete")


class Student(db.Model):
    student_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    student_name = db.Column(db.String(50), nullable=False)
    mobile_number = db.Column(db.String(15), nullable=False)
    college_name = db.Column(db.String(100), nullable=False)
    graduation_year = db.Column(db.Integer, nullable=False)
    student_course = db.Column(db.String(100), nullable=False)

    skills = db.Column(db.String(200), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    resume = db.Column(db.String(255))

    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # foreign key
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)

    # relationships
    user = db.relationship('User', back_populates='student')
    applications = db.relationship('Application', back_populates='student', cascade="all, delete", lazy=True)
    placement = db.relationship('Placement', back_populates='student', uselist=False)


class Company(db.Model):
    company_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    company_name = db.Column(db.String(100), nullable=False)
    mobile_number = db.Column(db.String(15), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    company_description = db.Column(db.String(255), nullable=False)

    is_approved = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # foreign key
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)

    # relationships
    user = db.relationship('User', back_populates='company')
    job_drives = db.relationship('JobDrive', back_populates='company', cascade="all, delete", lazy=True)
    placement = db.relationship('Placement', back_populates='company', lazy=True)