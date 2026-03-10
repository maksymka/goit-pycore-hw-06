from collections import UserDict
from typing import List, Optional


class Field:
    """Базовий клас для полів запису."""
    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    """Клас для зберігання імені контакту. Обов'язкове поле."""
    pass


class Phone(Field):
    """Клас для зберігання номера телефону з валідацією (10 цифр)."""
    def __init__(self, value: str):
        if not self._validate(value):
            raise ValueError("Номер телефону має складатися з 10 цифр.")
        super().__init__(value)

    def _validate(self, value: str) -> bool:
        """Перевіряє, чи складається номер рівно з 10 цифр."""
        return len(value) == 10 and value.isdigit()


class Record:
    """Клас для зберігання інформації про контакт."""
    def __init__(self, name: str):
        self.name: Name = Name(name)
        self.phones: List[Phone] = []

    def add_phone(self, phone_number: str) -> None:
        """Додає новий телефон до списку."""
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number: str) -> None:
        """Видаляє телефон зі списку за номером."""
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)

    def edit_phone(self, old_number: str, new_number: str) -> None:
        """Редагує існуючий номер телефону."""
        phone_to_edit = self.find_phone(old_number)
        if not phone_to_edit:
            raise ValueError(f"Номер {old_number} не знайдено.")
        
        # Створюємо новий об'єкт Phone для валідації нового номера
        new_phone = Phone(new_number)
        
        # Знаходимо індекс старого номера і замінюємо його
        index = self.phones.index(phone_to_edit)
        self.phones[index] = new_phone

    def find_phone(self, phone_number: str) -> Optional[Phone]:
        """Шукає об'єкт Phone за номером."""
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self) -> str:
        phones_str = '; '.join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


class AddressBook(UserDict):
    """Клас для зберігання та керування записами."""
    
    def add_record(self, record: Record) -> None:
        """Додає запис до адресної книги."""
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        """Знаходить запис за ім'ям."""
        return self.data.get(name)

    def delete(self, name: str) -> None:
        """Видаляє запис за ім'ям."""
        if name in self.data:
            del self.data[name]


if __name__ == "__main__":
    # Тестування функціональності
    
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    print("--- Всі контакти в книзі ---")
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(f"\nОновлений запис John: {john}")

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("5555555555") if john else None
    if found_phone:
        print(f"Знайдено телефон у {john.name.value if john else ''}: {found_phone}")

    # Видалення запису Jane
    book.delete("Jane")
    print(f"\nКнига після видалення Jane (кількість записів): {len(book.data)}")