from app.repositories.student_repository import get_student_debt, get_student_by_id 

def calculate_student_debt(student_id: int):
    student = get_student_by_id(student_id)

    if student is None:
        return {"message": "Ученик не найден"}

    debt_data = get_student_debt(student_id)

    if debt_data is None:
        return {
            "student_name": student.name,
            "debt": 0
        }

    else:
        return {
        "student_name": debt_data.name,
        "debt": debt_data.debt
        }


if __name__ == "__main__":
    print(calculate_student_debt(5))
    print(calculate_student_debt(1))
    print(calculate_student_debt(100))