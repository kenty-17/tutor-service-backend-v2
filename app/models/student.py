from decimal import Decimal
from sqlalchemy import Numeric, ForeignKey, CheckConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class StudentsORM(Base):
    __tablename__ = "students"

    student_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    contact: Mapped[str | None]
    cost_per_hour: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    is_active: Mapped[bool] = mapped_column(server_default=text("true"))

    parent_id: Mapped[int | None] = mapped_column(ForeignKey("parents.parent_id"))
    service_id: Mapped[int] = mapped_column(ForeignKey("services.service_id"))

    parent: Mapped["ParentORM | None"] = relationship(back_populates="students")
    service: Mapped["ServicesORM"] = relationship(back_populates="students")
    lessons: Mapped[list["LessonsORM"]] = relationship(back_populates="student")

    __table_args__ = (
        CheckConstraint(
            "cost_per_hour > 0",
            name="check_student_cost_positive",
        ),
    )