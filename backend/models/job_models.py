from extensions import db
from datetime import datetime


class JobDrive(db.Model):
    job_id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    job_title = db.Column(db.String(100), nullable=False)
    job_description = db.Column(db.String(255), nullable=False)
    job_requirements = db.Column(db.String(255), nullable=False)

    salary = db.Column(db.String(50), nullable=False)
    job_location = db.Column(db.String(100), nullable=False)

    deadline = db.Column(db.DateTime, nullable=False)

    status = db.Column(db.String(20), default="Pending")  # Pending / Approved / Closed
    is_active = db.Column(db.Boolean, default=True)

    created_at = db.Column(db.DateTime, default= datetime.utcnow)

    # foreign key
    company_id = db.Column(db.Integer, db.ForeignKey('company.company_id'), nullable=False)

    # relationships
    company = db.relationship('Company', back_populates='job_drives')
    applications = db.relationship('Application', back_populates='job', cascade="all, delete", lazy=True)
    placement = db.relationship('Placement', back_populates='job', lazy=True)