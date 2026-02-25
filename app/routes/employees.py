from fastapi import APIRouter, HTTPException, status
from mongoengine.errors import NotUniqueError
from ..models import Employee, Attendance
from ..schemas import EmployeeCreate
from ..utils import employee_to_dict

router = APIRouter(prefix="/api/employees", tags=["Employees"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate):
    try:
        emp = Employee(**employee.dict())
        emp.save()
        return employee_to_dict(emp)
    except NotUniqueError:
        raise HTTPException(
            status_code=400,
            detail="Employee ID already exists"
        )


@router.get("")
def list_employees():
    employees = Employee.objects()
    return [employee_to_dict(e) for e in employees]


@router.delete("/{employee_id}")
def delete_employee(employee_id: str):
    employee = Employee.objects(employee_id=employee_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    Attendance.objects(employee_id=employee_id).delete()
    employee.delete()

    return {"message": "Employee deleted successfully"}