"""
Mini-Project 06: Contact Book
Contact management system with input validation and search.
"""
from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class Contact:
    name: str
    phone: str
    email: str

class ContactBook:
    def __init__(self):
        self.contacts: dict[str, Contact] = {}

    def add_contact(self, name: str, phone: str, email: str) -> bool:
        if not name or len(phone) < 10 or "@" not in email:
            raise ValueError("Invalid contact parameters.")
        self.contacts[name.lower()] = Contact(name=name, phone=phone, email=email)
        return True

    def search(self, query: str) -> list[Contact]:
        q = query.lower()
        return [c for name_key, c in self.contacts.items() if q in name_key or q in c.email.lower()]

if __name__ == "__main__":
    book = ContactBook()
    book.add_contact("Siddharth Verma", "9876543210", "siddharth@example.com")
    book.add_contact("Pooja Nair", "9123456789", "pooja.nair@college.edu")
    matches = book.search("pooja")
    print(f"Found {len(matches)} contact: {matches[0].name} ({matches[0].email})")
