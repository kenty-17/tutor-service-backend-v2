from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class ServicesORM(Base):
    __tablename__ = "services"

    service_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)

    students: Mapped[list["StudentsORM"]] = relationship(back_populates="service")