from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    
    def __init__(self, value):
        super().__init__(value)

class Phone(Field):
    def __init__(self, value):
        if not self.valid_numer(value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


    def valid_numer(self, value):
        return value.isdigit() and len(value) == 10   

class Record():
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # реалізація класу
    def add_phone(self,phone_number):
        new_phone = Phone(phone_number)
        self.phones.append(new_phone)

    def edit_phone(self,old_number, new_number):
        for index, phone_obj in enumerate(self.phones):
            if phone_obj.value == old_number:
                self.phones[index] = Phone(new_number)
                return
        raise ValueError(f"Phone {old_number} not found.")

    def find_phone(self, phone_number):
        for phone_obj in self.phones:
            if phone_obj.value == phone_number:
                return phone_obj
        return None
    
    def remove_phone(self, phone_number):
        for index, phone_obj in enumerate(self.phones):
            if phone_obj.value == phone_number:
                self.phones.pop(index)
                return f"Phone {phone_number} removed."
        return f"Phone {phone_number} not found."

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record
        

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]
        else:
            print(f"Contact {name} not found.")

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())


# Створення нової адресної книги
book = AddressBook()

    # Створення запису для John
john_record = Record("John")
print(john_record)
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
book.add_record(john_record)

    # Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

    # Виведення всіх записів у книзі
     
print(book)

    # Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

    # Видалення запису Jane
book.delete("Jane")