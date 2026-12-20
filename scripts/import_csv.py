import csv
from app.models import ParentORM, ServicesORM, StudentsORM, LessonsORM, PaymentsORM, ReschedulesORM
from app.database.connection import session_factory
from decimal import Decimal
from datetime import datetime, date

def import_parents():
    with open("data/parents.csv", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                parent = ParentORM(
                    parent_id=int(row["parent_id"]),
                    name=row["name"],
                    contact=row["contact"],
                )

                session.add(parent)

            session.commit()

def import_services():
    with open("data/services.csv",encoding="utf-8") as file:
        reader=csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                service = ServicesORM(
                    service_id=int(row["service_id"]),
                    name = row["name"]
                )

                session.add(service)

            session.commit()

def import_students():
    with open("data/students.csv",encoding="utf-8") as file:
        reader=csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                student = StudentsORM(
                    student_id=int(row["student_id"]),
                    name=row["name"],
                    contact=row["contact"] if row["contact"] else None,
                    cost_per_hour=Decimal(row["cost_per_hour"].replace(",", "")),
                    is_active=row["is_active"].strip().lower() == "true", 
                    parent_id=int(row["parent_id"]) if row["parent_id"] else None,
                    service_id=int(row["service_id"])
                )

                session.add(student)

            session.commit()

def import_lessons():
    with open("data/lessons.csv",encoding="utf-8") as file:
        reader=csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                lesson=LessonsORM(
                    lesson_id=int(row["lesson_id"]),
                    start_at=datetime.strptime(row["start_at"], "%Y-%m-%d %H:%M:%S.%f %z"),
                    duration_min=int(row["duration_min"]),
                    status=row["status"] if row["status"] else None,
                    student_id=int(row["student_id"])
                )

                session.add(lesson)

            session.commit()

def import_payments():
    with open("data/payments.csv", encoding="utf-8") as file:
        reader=csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                payment = PaymentsORM(
                    payment_id=int(row["payment_id"]),
                    amount=Decimal(row["amount"].replace(",","")),
                    status=row["status"],
                    paid_at=date.fromisoformat(row["paid_at"]) if row["paid_at"] else None,
                    lesson_id=int(row["lesson_id"])
                )

                session.add(payment)
            session.commit()

def import_reschedules():
    with open("data/reschedules.csv", encoding="utf-8") as file:
        reader=csv.DictReader(file)

        with session_factory() as session:
            for row in reader:
                reschedule = ReschedulesORM(
                    reschedule_id=int(row["reschedule_id"]),
                    lesson_id=int(row["lesson_id"]),
                    new_lesson_id=int(row["new_lesson_id"]),
                    requested_by=row["requested_by"],
                    proposed_start_at=datetime.strptime(row["proposed_start_at"],"%Y-%m-%d %H:%M:%S.%f %z")
                )

                session.add(reschedule)

            session.commit()

if __name__ == "__main__":
    import_parents()
    import_services()
    import_students()
    import_lessons()
    import_payments()
    import_reschedules()