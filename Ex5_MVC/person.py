from dataclasses import dataclass

@dataclass
class Person:
    name: str
    address: str
    phone: str

    def __str__(self):
        return f"Name: {self.name}, Address: {self.address}, Phone: {self.phone}"