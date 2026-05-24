from datetime import datetime
from typing import Tuple, Optional

class PeselValidator:
    @staticmethod
    def validate(pesel: str, expected_gender: Optional[str] = None) -> Tuple[bool, str]:
        if not pesel or len(pesel) != 11 or not pesel.isdigit():
            return False, "PESEL musi składać się z 11 cyfr."

        # Suma kontrolna
        weights = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
        digits = [int(d) for d in pesel]
        checksum = sum(d * w for d, w in zip(digits[:10], weights))
        last_digit = (10 - (checksum % 10)) % 10
        
        if last_digit != digits[10]:
            return False, "Błędna suma kontrolna PESEL."

        # Walidacja daty
        year = int(pesel[0:2])
        month = int(pesel[2:4])
        day = int(pesel[4:6])

        century = 1900
        if 21 <= month <= 32:
            century = 2000
            month -= 20
        elif 41 <= month <= 52:
            century = 2100
            month -= 40
        elif 61 <= month <= 72:
            century = 2200
            month -= 60
        elif 81 <= month <= 92:
            century = 1800
            month -= 80

        full_year = century + year
        try:
            datetime(full_year, month, day)
        except ValueError:
            return False, f"Błędna data w PESEL: {full_year}-{month:02d}-{day:02d}"

        # Walidacja płci
        gender_digit = digits[9]
        is_female = gender_digit % 2 == 0
        pesel_gender = "Kobieta" if is_female else "Mężczyzna"

        if expected_gender and expected_gender.lower() != pesel_gender.lower():
            return False, f"Niezgodność płci: PESEL wskazuje na {pesel_gender}."

        return True, "OK"
