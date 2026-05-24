import json
import os
from typing import List
from app.models.student import Student
from app.repositories.base_repository import StudentRepository

class JsonStudentRepository(StudentRepository):
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.students: List[Student] = []
        self.last_index: int = 0
        self.load()

    def add(self, student: Student) -> None:
        self.students.append(student)
        self.save()

    def get_all(self) -> List[Student]:
        return self.students

    def delete(self, index_number: str) -> bool:
        original_count = len(self.students)
        self.students = [s for s in self.students if s.index_number != index_number]
        if len(self.students) < original_count:
            self.save()
            return True
        return False

    def update(self, student: Student) -> bool:
        for i, s in enumerate(self.students):
            if s.index_number == student.index_number:
                self.students[i] = student
                self.save()
                return True
        return False

    def save(self) -> None:
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        data = {
            "last_index": self.last_index,
            "students": [s.to_dict() for s in self.students]
        }
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load(self) -> None:
        if not os.path.exists(self.file_path):
            self.students = []
            self.last_index = 0
            return
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                content = json.load(f)
                # Handle both old and new format
                if isinstance(content, dict):
                    self.last_index = content.get("last_index", 0)
                    self.students = [Student.from_dict(item) for item in content.get("students", [])]
                else:
                    # Legacy format (just a list)
                    self.students = [Student.from_dict(item) for item in content]
                    if self.students:
                        self.last_index = max(int(s.index_number) for s in self.students if s.index_number.isdigit())
                    else:
                        self.last_index = 0
        except (json.JSONDecodeError, FileNotFoundError, ValueError):
            self.students = []
            self.last_index = 0

    def get_next_index(self) -> str:
        self.last_index += 1
        self.save()
        return str(self.last_index)
