from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class Student(BaseModel):
    full_name:str = Field(..., min_length = 3)
    email : EmailStr
    age:int = Field(ge = 15, le = 60)
    phone:str = Field(..., pattern=r"^\d{10,11}$")
    course:str = Field(...,max_length = 200)


@app.post("/students/register")
def register_student(student: Student):
    return {
        "message": "Đăng ký học viên thành công",
        "data": student.model_dump()
    }