# Dokumentacja Techniczna - System Zarządzania Studentami

## 1. Architektura i Podział na Pliki
Projekt został zaprojektowany w sposób modularny, aby zapewnić łatwą konserwację i rozbudowę. Podział na foldery odzwierciedla separację odpowiedzialności (Separation of Concerns):

*   `app/models/student.py`: Zawiera klasę `Student` (wykorzystującą `dataclass`), która definiuje strukturę danych studenta.
*   `app/repositories/`: Warstwa dostępu do danych. 
    *   `base_repository.py`: Definiuje abstrakcyjny interfejs, co pozwala na łatwą zamianę bazy JSON na inną w przyszłości.
    *   `json_repository.py`: Konkretna implementacja obsługująca zapis i odczyt z plików JSON.
*   `app/services/student_service.py`: Logika biznesowa. Tu odbywa się walidacja, sortowanie i procesowanie danych przed ich zapisem.
*   `app/ui/console_ui.py`: Warstwa prezentacji (Interfejs użytkownika). Odpowiada za wyświetlanie menu i komunikację z użytkownikiem.
*   `app/utils/pesel_validator.py`: Wydzielona logika walidacji numeru PESEL.
*   `main.py`: Główny plik uruchomieniowy, który "składa" wszystkie komponenty w całość (Dependency Injection).

## 2. Zasady SOLID w projekcie
Aplikacja realizuje kluczowe zasady dobrego projektowania:
*   **Single Responsibility (S)**: Każda klasa ma jedno zadanie (np. `PeselValidator` tylko waliduje, `JsonStudentRepository` tylko zapisuje).
*   **Open/Closed (O)**: System jest gotowy na nowe funkcje (np. nowe pola danych) bez modyfikacji rdzenia logiki zapisu.
*   **Dependency Inversion (D)**: Serwis nie zależy od konkretnego pliku, ale od interfejsu repozytorium.

## 3. Walidacja numeru PESEL
Mechanizm walidacji w `PeselValidator` jest bardzo szczegółowy:
1.  **Długość i znaki**: Sprawdzenie, czy to 11 cyfr.
2.  **Suma kontrolna**: Zastosowano oficjalne wagi [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]. Ostatnia cyfra PESEL musi zgadzać się z wynikiem obliczeń.
3.  **Poprawność daty**: System rozpoznaje miesiące dla osób urodzonych w różnych stuleciach (np. dodanie 20 do miesiąca dla osób urodzonych po roku 2000). Sprawdza też, czy dana data (np. 29 luty w roku nieprzestępnym) w ogóle istnieje.
4.  **Zgodność płci**: 10. cyfra PESEL (parzysta dla kobiet, nieparzysta dla mężczyzn) jest porównywana z płcią podaną przez użytkownika.

## 4. Zapis danych i Zarządzanie Indeksami
*   **Format JSON**: Dane są przechowywane w pliku `data/students.json` w strukturze słownikowej.
*   **Unikalność i Trwałość Indeksów**: 
    *   Wprowadzono licznik `last_index`, który jest zapisywany w pliku. 
    *   Przy dodawaniu nowego studenta licznik jest zwiększany, co gwarantuje, że **numer indeksu nigdy nie zostanie użyty ponownie**, nawet jeśli student o tym numerze został usunięty. Jest to zachowanie typowe dla profesjonalnych baz danych.
*   **Unikalność PESEL**: Serwis przed dodaniem studenta przeszukuje bazę, aby upewnić się, że dany numer PESEL nie jest już przypisany do innej osoby.

## 5. Obsługa Płci
Dla wygody użytkownika system akceptuje skróty `k` oraz `m`, które są automatycznie zamieniane na pełne nazwy "Kobieta" i "Mężczyzna". Każda inna wartość jest odrzucana przez walidator.

## 6. Instrukcja uruchomienia i wskazówki do prezentacji

### Uruchamianie aplikacji
Aby poprawnie uruchomić system, należy otworzyć terminal (konsolę) w głównym katalogu projektu i wpisać polecenie:
```bash
python main.py
```
*Uwaga:* Projekt korzysta z profesjonalnych ścieżek importu (np. `from app.models...`). Próba uruchomienia skryptów ze środka folderu `app/` zakończy się błędem. Głównym i jedynym punktem wejścia jest `main.py`.

### Co warto pokazać na obronie projektu?
Aby udowodnić wysoką jakość kodu, podczas prezentacji warto zademonstrować następujące scenariusze:
1. **Walidacja Płci:** Przy dodawaniu studenta wpisz losowy ciąg znaków (np. "nie wiem") jako płeć – system to zablokuje. Następnie wpisz samo "k" – system inteligentnie rozpozna to jako "Kobieta".
2. **Blokada duplikatów PESEL:** Skopiuj PESEL już istniejącego studenta i spróbuj dodać nową osobę z tym samym numerem. Aplikacja natychmiast odrzuci taką próbę, chroniąc spójność bazy.
3. **Trwałość numeracji (Indeksów):** Dodaj studenta (otrzyma np. indeks 8). Następnie go usuń. Dodaj kolejnego studenta – system nada mu indeks 9, a nie 8. To udowadnia, że system zarządza ID w sposób profesjonalny, uniemożliwiając przypisanie historii starego studenta nowej osobie.

### Pytanie o bazę danych (JSON vs SQL)
Jeśli padnie pytanie *"Dlaczego użyto plików JSON, a nie bazy SQL?"*, idealna odpowiedź brzmi:
*"Zgodnie z zasadą Dependency Inversion (litera D w SOLID) oraz wzorcem projektowym Repository, główna logika naszej aplikacji nie ma pojęcia o istnieniu plików JSON. Nasz `StudentService` operuje wyłącznie na abstrakcyjnym interfejsie. JSON został użyty zgodnie z sugestią, ale gdyby zaszła potrzeba przejścia na bazę PostgreSQL, wystarczy napisać nową klasę `SqlStudentRepository`, która podmieni `JsonStudentRepository` w pliku `main.py`. Reszta systemu nawet tego nie zauważy."*

### Gdzie zapisują się dane?
Plik bazy to `data/students.json`. Aplikacja jest bezpieczna – jeśli plik lub folder `data/` zostanie przypadkowo usunięty, program nie zawiesi się, lecz przy kolejnym uruchomieniu i zapisie sam odtworzy potrzebne struktury katalogów i czysty plik bazy.

