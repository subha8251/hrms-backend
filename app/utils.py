def employee_to_dict(employee):
    return {
        "employee_id": employee.employee_id,
        "full_name": employee.full_name,
        "email": employee.email,
        "department": employee.department,
    }


def attendance_to_dict(att):
    return {
        "date": att.date,
        "status": att.status,
    }