from fastapi import FastAPI
from routers.student import router
from database.database import Base, engine


app = FastAPI(title = "Student Management System")


Base.metadata.create_all(bind=engine)



app.include_router(router)