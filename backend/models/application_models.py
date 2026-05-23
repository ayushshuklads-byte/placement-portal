from extensions import db
from datetime import datetime


class Application(db.Model):
    application_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job_drive.job_id'), nullable=False)

    application_status = db.Column(db.String(20), default="Applied")
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)

    # relationships
    student = db.relationship('Student', back_populates='applications')
    job = db.relationship('JobDrive', back_populates='applications')

    __table_args__ = (
        db.UniqueConstraint('student_id', 'job_id', name='unique_application'),
    )


class Placement(db.Model):
    placement_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    student_id = db.Column(db.Integer, db.ForeignKey('student.student_id'), nullable=False, unique=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.company_id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job_drive.job_id'), nullable=False)

    placement_date = db.Column(db.DateTime, default=datetime.utcnow)
    salary_package = db.Column(db.String(50), nullable=False)

    # relationships
    student = db.relationship('Student', back_populates='placement')
    company = db.relationship('Company', back_populates='placement')
    job = db.relationship('JobDrive', back_populates='placement')