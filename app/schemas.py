from pydantic import BaseModel, Field


class StudentIn(BaseModel):
    name : str = Field(min_length = 2, max_length = 100)
    email : str
    age : int = Field(gt = 0, le = 100)
    branch : str = Field(min_length = 2, max_length = 100)
    marks : float = Field(gt = 0, le = 100)
    
class IdOut(BaseModel):
    id : int
    message : str
    
    
class StudentOut(BaseModel):
    id : int
    name : str = Field(min_length = 2, max_length = 100)
    email : str
    age : int = Field(gt = 0, le = 100)
    branch : str = Field(min_length = 2, max_length = 100)
    marks : float = Field(gt = 0, le = 100)
    
    
    