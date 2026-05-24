from dataclasses import dataclass, asdict

@dataclass
class Student:
    first_name: str
    last_name: str
    address: str
    index_number: str
    pesel: str
    gender: str

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
