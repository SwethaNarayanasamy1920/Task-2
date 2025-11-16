from pydantic import BaseModel

class Student(BaseModel):
    name: str
    math: int
    science: int
    english: int
class StudentUpdate(BaseModel):
    name: str | None = None
    math: int | None = None
    science: int | None = None
    english: int | None = None
