from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

courses_db = {}

class Course(BaseModel):
    id: str
    name: str
    professor: str
    credit: int

@app.get("/")
def read_root():
    return {"msg": "hello world"}


@app.get("/courses/", response_model=List[Course])
def get_all_courses():
    return list(courses_db.values())


@app.post("/courses/", response_model=Course)
def create_course(course: Course):
    if course.id in courses_db:
        raise HTTPException(status_code=400, detail="Course ID already exists")
    courses_db[course.id] = course
    return course

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)