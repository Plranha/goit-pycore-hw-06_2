from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)
    
class Name(Field):
		pass

class Phone(Field):
    def __init__(self,value):
           if not self.is_valid_phone(value):
                  raise ValueError("Номер телефону повинен бути 10-значним.")
           super().__init__(value)

    def is_valid_phone(self,phone):
           return phone.isdigit() and len(phone) == 10

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self,phone_number):
      phone_obj = Phone(phone_number) # Тут створюємо об'єкт Телефон
      self.phones.append(phone_obj)   # Тут я додаю його до списку
    
    def remove_phone(self, phone_number):
       for p in self.phones:
           if p.value == phone_number:
               self.phones.remove(p)  
               break      
    
    def edit_phone(self, old_phone, new_phone):
        for phone in self.phones:
           if phone.value == old_phone:
               self.phones[self.phones.index(phone)] = Phone(new_phone)
               break
    
    def find_phone(self, phone_number):
       for p in self.phones: 
           if p.value == phone_number:
               return p
       return None
                  
    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
            key = record.name.value
            self.data[key] = record


    def find_phone(self, name):
        return self.data.get(name)
    

    def remove_phone(self,name):
         if name in self.data:
              del self.data[name]

addressbook = AddressBook()
                  

oleh_record = Record('Oleh')
oleh_record.add_phone('3809964412')
oleh_record.add_phone('3809876645')
addressbook.add_record(oleh_record)

found_phone = oleh_record.find_phone('3809964412')
print(found_phone)
print(found_phone.value)