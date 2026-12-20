from fastapi import FastAPI, HTTPException
from app.services.student_service import calculate_student_debt
from app.schemas.student import StudentDebtResponse

app=FastAPI()

@app.get("/")
def read_root():
    return {"message": "Tutor Service API"}

@app.get("/students/{student_id}/debt", response_model=StudentDebtResponse)
def get_student_debt_endpoint(student_id: int):
    result = calculate_student_debt(student_id)

    if "message" in result:
        raise HTTPException(
            status_code=404,
            detail=result["message"]
        )
    return result