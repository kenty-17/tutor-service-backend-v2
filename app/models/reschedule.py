from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class ReschedulesORM(Base):
    __tablename__ = "reschedules"

    reschedule_id: Mapped[int] = mapped_column(primary_key=True)

    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.lesson_id"))
    new_lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.lesson_id"), unique=True)

    requested_by: Mapped[str]
    proposed_start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    requested_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    original_lesson: Mapped["LessonsORM"] = relationship(back_populates="reschedules_as_original", foreign_keys=[lesson_id])

    new_lesson: Mapped["LessonsORM"] = relationship(back_populates="reschedules_as_new", foreign_keys=[new_lesson_id])

    __table_args__ = (
        CheckConstraint(
            "requested_by IN ('Ученик', 'Родитель', 'Репетитор')",
            name="check_reschedule_requested_by",
        ),
    )