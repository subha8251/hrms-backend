from fastapi import APIRouter, HTTPException, status
from ..models import Attendance, Employee
from ..schemas import AttendanceCreate
from ..utils import attendance_to_dict

router = APIRouter(prefix="/api/attendance", tags=["Attendance"])


@router.post("", status_code=status.HTTP_201_CREATED)
def mark_attendance(attendance: AttendanceCreate):
    employee = Employee.objects(employee_id=attendance.employee_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    if attendance.status not in ["Present", "Absent"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    att = Attendance(
        employee_id=attendance.employee_id,
        date=str(attendance.date),
        status=attendance.status
    )
    att.save()

    return attendance_to_dict(att)


@router.get("/{employee_id}")
def get_attendance(employee_id: str):
    employee = Employee.objects(employee_id=employee_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    records = Attendance.objects(employee_id=employee_id)
    return [attendance_to_dict(r) for r in records]