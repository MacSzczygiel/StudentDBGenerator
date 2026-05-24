import os
from app.repositories.json_repository import JsonStudentRepository
from app.services.student_service import StudentService
from app.ui.console_ui import ConsoleUI

def main():
    # Configuration
    data_file = os.path.join("data", "students.json")
    
    # Dependency Injection
    repository = JsonStudentRepository(data_file)
    service = StudentService(repository)
    ui = ConsoleUI(service)
    
    # Start Application
    try:
        ui.run()
    except KeyboardInterrupt:
        print("\nPrzerwano przez użytkownika. Zamykanie...")

if __name__ == "__main__":
    main()
