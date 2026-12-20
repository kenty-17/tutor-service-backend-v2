from pydantic import BaseModel

class StudentDebtResponse(BaseModel):
    student_name: str
    debt: float