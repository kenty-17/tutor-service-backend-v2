from sqlalchemy import select, func
from app.database.connection import session_factory
from app.models import StudentsORM, LessonsORM, PaymentsORM

def get_student_debt(student_id: int):
    with session_factory() as session:
        stmt=(select(StudentsORM.name, func.sum(PaymentsORM.amount).label('debt'))
              .join(LessonsORM, StudentsORM.student_id==LessonsORM.student_id)
              .join(PaymentsORM, LessonsORM.lesson_id==PaymentsORM.lesson_id)
              .where(LessonsORM.status=='Проведено', PaymentsORM.status=='Не оплачено', StudentsORM.student_id==student_id)
              .group_by(StudentsORM.student_id, StudentsORM.name))

        result=session.execute(stmt)
        return result.one_or_none()

def get_student_by_id(student_id: int):
    with session_factory() as session:
        stmt = select(StudentsORM).where(StudentsORM.student_id == student_id)
        return session.scalars(stmt).first()

if __name__ == "__main__":
    result= get_student_debt(100)
    print(result)
    result2=get_student_by_id(100)
    print(result2)