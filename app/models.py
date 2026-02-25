from mongoengine import Document, StringField, DateTimeField
from datetime import datetime


class Employee(Document):
    employee_id = StringField(required=True, unique=True)
    full_name = StringField(required=True)
    email = StringField(required=True)
    department = StringField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "employees",
        "indexes": ["employee_id"],
    }


class Attendance(Document):
    employee_id = StringField(required=True)
    date = StringField(required=True)
    status = StringField(required=True, choices=["Present", "Absent"])
    created_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "attendance",
        "indexes": ["employee_id"],
    }