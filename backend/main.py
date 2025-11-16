from fastapi import FastAPI, HTTPException
from backend.schemas import Student, StudentUpdate
from backend.data_store import students
from backend.utils import calculate_average

app = FastAPI()
#check the api is working or not
@app.get("/students")
def get_students():
    return {"data": students}

# caluclate the average score
@app.get("/students/average")
def get_average_scores():
    averages = [{
        "id": s["id"],
        "name": s["name"],
        "average": calculate_average(s)
    } for s in students]

    return {"averages": averages}

#To add a new student 
@app.post("/students")
def add_student(student: Student):
    new_id = max(s["id"] for s in students) + 1 if students else 1
    new_student = student.dict()
    new_student["id"] = new_id
    students.append(new_student)
    return {"message": "Student added", "student": new_student}

#To update the student details
@app.put("/students/{student_id}")
def update_student(student_id: int, student_update: StudentUpdate):
    for s in students:
        if s["id"] == student_id:
            updates = student_update.dict(exclude_unset=True)
            s.update(updates)
            return {"message": "Student updated", "student": s}

    raise HTTPException(status_code=404, detail="Student not found")

#To delete a student, if needed
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Student deleted"}

    raise HTTPException(status_code=404, detail="Student not found")

# Error handling has been provided in update and delete operation to stimulate and identify the issues easily.