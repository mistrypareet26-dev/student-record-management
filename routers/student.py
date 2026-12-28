from fastapi import APIRouter, Depends

from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.schemas import StudentIn, IdOut, StudentOut, IdIn
from database.database import get_db
from database.models import Student

from sqlalchemy.orm import Session

router = APIRouter()



@router.post("/students", response_model = IdOut)
def create_student(request : StudentIn, db : Session = Depends(get_db)):
    
    new_student = Student(
        name = request.name,
        email = request.email,
        age = request.age,
        branch = request.branch,
        marks = request.marks
    )
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return {
        "message" : "Student created successfully",
        "id" : new_student.id
        }
    except IntegrityError:
        db.rollback
        raise HTTPException(
            status_code=409,
            detail="Student already exists"
        )
    
    
@router.get("/students/{id}", response_model = StudentOut)
def get_student(id : int, db : Session = Depends(get_db)):
    student = db.get(Student, id)
    
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
        
    return {
        "id" : student.id,
        "name" : student.name,
        "email" : student.email,
        "age" : student.age,
        "branch" : student.branch,
        "marks" : student.marks
    }
        
    
    
    
    
    