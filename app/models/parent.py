from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class ParentORM(Base):
    __tablename__ = "parents"

    parent_id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    contact: Mapped[str]

    students: Mapped[list["StudentsORM"]] = relationship(back_populates="parent")