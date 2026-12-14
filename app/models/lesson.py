from datetime import datetime
from sqlalchemy import DateTime, SmallInteger, ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class LessonsORM(Base):
    __tablename__ = "lessons"

    lesson_id: Mapped[int] = mapped_column(primary_key=True)
    start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    duration_min: Mapped[int] = mapped_column(SmallInteger)
    status: Mapped[str | None]

    student_id: Mapped[int] = mapped_column(ForeignKey("students.student_id"))

    student: Mapped["StudentsORM"] = relationship(back_populates="lessons")
    payment: Mapped["PaymentsORM | None"] = relationship(back_populates="lesson")

    reschedules_as_original: Mapped[list["ReschedulesORM"]] = relationship(back_populates="original_lesson",foreign_keys="ReschedulesORM.lesson_id")

    reschedules_as_new: Mapped[list["ReschedulesORM"]] = relationship(back_populates="new_lesson", foreign_keys="ReschedulesORM.new_lesson_id")

    __table_args__ = (
        CheckConstraint(
            "duration_min between 60 and 120",
            name="check_lesson_duration_min",
        ),
        CheckConstraint(
            "status in ('Проведено', 'Перенесено', 'Отменено')",
            name="check_lesson_status",
        ),
    )