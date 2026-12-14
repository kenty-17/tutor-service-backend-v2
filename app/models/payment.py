from datetime import date
from decimal import Decimal
from sqlalchemy import Date, Numeric, ForeignKey, CheckConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class PaymentsORM(Base):
    __tablename__ = "payments"

    payment_id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[str] = mapped_column(server_default=text("'Не оплачено'"))
    paid_at: Mapped[date | None] = mapped_column(Date)

    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.lesson_id"), unique=True)

    lesson: Mapped["LessonsORM"] = relationship(back_populates="payment")

    __table_args__ = (
        CheckConstraint(
            "amount >= 0",
            name="check_payment_amount_non_negative",
        ),
        CheckConstraint(
            "status in ('Оплачено','Не оплачено')",
            name="check_payment_status",
        ),
        CheckConstraint(
            "(status = 'Оплачено') = (paid_at is not null)",
            name="check_payment_paid_at_consistency",
        ),
    )