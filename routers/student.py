from fastapi import APIRouter, Depends, Query

from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.schemas import StudentIn, IdOut, StudentOut
from database.database import get_db
from database.models import Student

from sqlalchemy.orm import Session

from sqlalchemy import and_

router = APIRouter()



@router.post("/students", response_model = IdOut)
def create_student(request : StudentIn, 
                   db : Session = Depends(get_db)):
    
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
            "id" : new_student.id,
            "message" : "Student created successfully"
        }
    except IntegrityError:
        db.rollback
        raise HTTPException(
            status_code=409,
            detail="Student already exists"
        )
        

@router.get("/students/search", response_model = list[StudentOut])
def search_students(name : str = None, 
                    branch : str = None, 
                    db : Session = Depends(get_db)):
    
    if name is not None and branch is not None:
        students = db.query(Student).filter(
            and_(
                Student.name.ilike(f"%{name}%"),
                Student.branch.ilike(f"%{branch}%")
            )
        )
    
    elif name is not None:
        students = db.query(Student).filter(
            Student.name.ilike(f"%{name}%")
            ).all()
        
    elif branch is not None:
        students = db.query(Student).filter(
            Student.branch.ilike(f"%{branch}%")
            ).all()
    
    else:
        raise HTTPException(
            status_code = 400,
            detail = "Please Provide the name or branch to search"
        )
        
        
    if not students:
        raise HTTPException(
            status_code = 404,
            detail = "No Matching Student found"
        )
        
    return students
    
    
    
    
    
@router.get("/students/{id}", response_model = StudentOut)
def get_student(id : int, 
                db : Session = Depends(get_db)):
    
    student = db.get(Student, id)
    
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Non-existing student ID"
        )
        
    return {
        "id" : student.id,
        "name" : student.name,
        "email" : student.email,
        "age" : student.age,
        "branch" : student.branch,
        "marks" : student.marks
    }
        
    
@router.put("/students/{id}", response_model =IdOut)
def update_student(request : StudentIn, 
                   id : int, 
                   db : Session = Depends(get_db)):
    
    student = db.get(Student, id)
    
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Non-existing student ID"
        )
        
    try:
        student.name = request.name
        student.email = request.email
        student.age = request.age
        student.branch = request.branch
        student.marks = request.marks
        
        db.commit()
        db.refresh(student)
        
        return {
            "id" : student.id,
            "message" : "Student updated successfully"
        }
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code = 409,
            detail="Email already belonging to another student"   
        )
        
        

@router.delete("/students/{id}", response_model = IdOut)
def delete_student(id : int, 
                   db : Session = Depends(get_db)):
    
    student = db.get(Student, id)
    
    if not student:
        raise HTTPException(
            status_code = 404,
            detail = "Non-existing student ID"
        )
    
    db.delete(student)
    db.commit()
    
    return {
        "id" : student.id,
        "message" : "Student updated successfully"
        } 
    

@router.get("/students", response_model = list[StudentOut])
def get_all_students(page : int = Query(default = 1, ge = 1), 
                     limit : int = Query(default = 10, ge = 1, le = 100), 
                     db : Session = Depends(get_db)):
    
    offset = (page - 1)*limit
    
    students = db.query(Student).offset(offset).limit(limit).all()
    
    if not students:
        raise HTTPException(
            status_code = 404,
            detail = "Students not found"
        )
    
    return students


