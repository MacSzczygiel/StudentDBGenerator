from typing import List, Optional, Tuple
from app.models.student import Student
from app.repositories.base_repository import StudentRepository
from app.utils.pesel_validator import PeselValidator

class StudentService:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def add_student(self, first_name: str, last_name: str, address: str, 
                    pesel: str, gender: str) -> Tuple[bool, str]:
        # Normalizacja płci
        gender_map = {'k': 'Kobieta', 'm': 'Mężczyzna', 'kobieta': 'Kobieta', 'mężczyzna': 'Mężczyzna'}
        normalized_gender = gender_map.get(gender.lower())
        
        if not normalized_gender:
            return False, "Nieprawidłowa płeć. Dozwolone: Kobieta (K) lub Mężczyzna (M)."

        # Walidacja PESEL
        is_valid, msg = PeselValidator.validate(pesel, normalized_gender)
        if not is_valid:
            return False, msg

        # Sprawdzenie unikalności PESEL
        if any(s.pesel == pesel for s in self.repository.get_all()):
            return False, f"Student z numerem PESEL {pesel} już istnieje w bazie."

        # Generowanie numeru indeksu
        next_index = self.repository.get_next_index()

        student = Student(first_name, last_name, address, next_index, pesel, normalized_gender)
        self.repository.add(student)
        return True, f"Student dodany pomyślnie. Numer indeksu: {next_index}"

    def get_all_students(self) -> List[Student]:
        return self.repository.get_all()

    def search_by_last_name(self, last_name: str) -> List[Student]:
        return [s for s in self.repository.get_all() if last_name.lower() in s.last_name.lower()]

    def search_by_pesel(self, pesel: str) -> List[Student]:
        return [s for s in self.repository.get_all() if pesel in s.pesel]

    def sort_by_last_name(self, reverse: bool = False) -> List[Student]:
        return sorted(self.repository.get_all(), key=lambda x: x.last_name.lower(), reverse=reverse)

    def sort_by_pesel(self, reverse: bool = False) -> List[Student]:
        return sorted(self.repository.get_all(), key=lambda x: x.pesel, reverse=reverse)

    def delete_student(self, index_number: str) -> bool:
        return self.repository.delete(index_number)

    def update_student(self, index_number: str, **kwargs) -> Tuple[bool, str]:
        students = self.repository.get_all()
        student = next((s for s in students if s.index_number == index_number), None)
        
        if not student:
            return False, "Student nie znaleziony."

        if 'gender' in kwargs:
            gender_map = {'k': 'Kobieta', 'm': 'Mężczyzna', 'kobieta': 'Kobieta', 'mężczyzna': 'Mężczyzna'}
            normalized_gender = gender_map.get(kwargs['gender'].lower())
            if not normalized_gender:
                return False, "Nieprawidłowa płeć. Dozwolone: Kobieta (K) lub Mężczyzna (M)."
            kwargs['gender'] = normalized_gender

        for key, value in kwargs.items():
            if key == 'pesel' and value != student.pesel:
                if any(s.pesel == value and s.index_number != index_number for s in students):
                    return False, f"Inny student już posiada numer PESEL {value}."
            
            if hasattr(student, key) and value:
                setattr(student, key, value)

        is_valid, msg = PeselValidator.validate(student.pesel, student.gender)
        if not is_valid:
            return False, msg

        success = self.repository.update(student)
        return success, "Dane studenta zaktualizowane pomyślnie." if success else "Aktualizacja nie powiodła się."
