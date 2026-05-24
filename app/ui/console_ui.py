import sys
from app.services.student_service import StudentService

class ConsoleUI:
    def __init__(self, service: StudentService):
        self.service = service

    def show_menu(self):
        print("\n=== System Zarządzania Studentami ===")
        print("1. Wyświetl wszystkich studentów")
        print("2. Dodaj nowego studenta")
        print("3. Szukaj studenta po nazwisku")
        print("4. Szukaj studenta po numerze PESEL")
        print("5. Sortuj listę po nazwisku")
        print("6. Sortuj listę po numerze PESEL")
        print("7. Usuń studenta po numerze indeksu")
        print("8. Aktualizuj dane studenta")
        print("0. Wyjście")

    def run(self):
        while True:
            self.show_menu()
            choice = input("\nWybierz opcję: ")

            if choice == '1':
                self.display_students(self.service.get_all_students())
            elif choice == '2':
                self.add_student()
            elif choice == '3':
                name = input("Podaj nazwisko: ")
                self.display_students(self.service.search_by_last_name(name))
            elif choice == '4':
                pesel = input("Podaj PESEL: ")
                self.display_students(self.service.search_by_pesel(pesel))
            elif choice == '5':
                self.display_students(self.service.sort_by_last_name())
            elif choice == '6':
                self.display_students(self.service.sort_by_pesel())
            elif choice == '7':
                idx = input("Podaj numer indeksu studenta do usunięcia: ")
                if self.service.delete_student(idx):
                    print("Student usunięty.")
                else:
                    print("Nie znaleziono studenta o tym numerze indeksu.")
            elif choice == '8':
                self.update_student()
            elif choice == '0':
                print("Zamykanie aplikacji...")
                sys.exit()
            else:
                print("Nieprawidłowa opcja, spróbuj ponownie.")

    def display_students(self, students):
        if not students:
            print("Brak studentów do wyświetlenia.")
            return

        header = f"{'Indeks':<10} | {'Nazwisko':<15} | {'Imię':<12} | {'Adres':<20} | {'PESEL':<12} | {'Płeć':<10}"
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        for s in students:
            print(f"{s.index_number:<10} | {s.last_name:<15} | {s.first_name:<12} | {s.address:<20} | {s.pesel:<12} | {s.gender:<10}")
        print("-" * len(header))

    def add_student(self):
        print("\nDodawanie nowego studenta:")
        first_name = input("Imię: ")
        last_name = input("Nazwisko: ")
        address = input("Adres: ")
        pesel = input("PESEL: ")
        gender = input("Płeć (K/M): ")

        success, msg = self.service.add_student(first_name, last_name, address, pesel, gender)
        print(msg)

    def update_student(self):
        idx = input("Podaj numer indeksu studenta do aktualizacji: ")
        print("Pozostaw puste, aby nie zmieniać pola.")
        first_name = input("Nowe imię: ")
        last_name = input("Nowe nazwisko: ")
        address = input("Nowy adres: ")
        pesel = input("Nowy PESEL: ")
        gender = input("Nowa płeć (K/M): ")

        updates = {}
        if first_name: updates['first_name'] = first_name
        if last_name: updates['last_name'] = last_name
        if address: updates['address'] = address
        if pesel: updates['pesel'] = pesel
        if gender: updates['gender'] = gender

        if not updates:
            print("Brak zmian do wprowadzenia.")
            return

        success, msg = self.service.update_student(idx, **updates)
        print(msg)
