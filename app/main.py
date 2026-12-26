from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Student Management API",
    description="A beginner-friendly FastAPI project for learning GitHub Actions CI.",
    version="1.0.0",
)

students = [
    {"id": 1, "name": "Shyam", "course": "Python"},
    {"id": 2, "name": "Rahul", "course": "Java"},
    {"id": 3, "name": "Priya", "course": "Azure"},
]


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


@app.get("/students")
def get_students():
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")
