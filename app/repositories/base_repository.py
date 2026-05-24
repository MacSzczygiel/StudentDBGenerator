from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.student import Student

class StudentRepository(ABC):
    @abstractmethod
    def add(self, student: Student) -> None:
        pass

    @abstractmethod
    def get_all(self) -> List[Student]:
        pass

    @abstractmethod
    def delete(self, index_number: str) -> bool:
        pass

    @abstractmethod
    def update(self, student: Student) -> bool:
        pass

    @abstractmethod
    def save(self) -> None:
        pass

    @abstractmethod
    def load(self) -> None:
        pass

    @abstractmethod
    def get_next_index(self) -> str:
        pass
