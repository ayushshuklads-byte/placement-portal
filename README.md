#  Placement Portal Application (PPA)

A full-stack web application to manage campus recruitment activities for institutes, companies, and students.

---

## Problem Statement

Many institutes rely on manual processes (emails, spreadsheets) for placements, which leads to inefficiency.

This project solves that by providing a centralized system where:
Admin manages companies, students, and drives
Companies post jobs and hire students
Students apply and track applications

---

##  Tech Stack

**Frontend:** Vue.js + Bootstrap  
**Backend:** Flask (Python)  
**Database:** SQLite  
**Authentication:** JWT  
**Caching:** Redis  
**Async Tasks:** Celery  
**Scheduler:** Celery Beat  

---

##  User Roles

###  Admin
Approve/reject companies
Approve/reject job drives
View dashboards and statistics
Search students/companies
Deactivate users

---

### Company
Register and wait for admin approval
Create placement drives
View applications
Shortlist/select students
Manage job drives

---

### Student
Register and login
View available jobs
Apply for jobs
Track application status
Upload resume
Export applications as CSV

---

## Key Features
WT-based Authentication & Role-based Access
Dashboard for Admin, Company, and Student
Resume Upload System
CSV Export using Celery (Async Task)
Redis Caching for performance
Scheduled Jobs (Celery Beat)

Daily reminders
 Monthly reports
 Duplicate application prevention

---

##  System Architecture

Vue (Frontend)
↓
Flask API (Backend)
↓
SQLite Database
↓
Redis (Cache + Broker)
↓
Celery Worker (Async Tasks)
↓
Celery Beat (Scheduler)

---

##  How to Run the Project

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate   (for MAC)
pip install -r requirements.txt
python app.py