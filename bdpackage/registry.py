
import csv
import datetime

from datetime import datetime

class Person:

    def __init__(self, name, birthday):
        self.set_name(name)
        self.set_birthday(birthday)

        
    def get_name(self):
        return self.__name

    def get_birthday(self):
        return self.__birthday


    def set_name(self, name):
        self.__name = name

    def set_birthday(self, birthday):
        self.__birthday = birthday

    def __str__(self):
        return f"{self.__name}'s birthday is {self.__birthday}."            

        
    
class VIPContact(Person):

    def __init__(self, name, birthday, notes):
        super().__init__(name, birthday)
        self._notes = notes

    def get_notes(self):
        return self._notes

    def set_notes(self, notes):
        self._notes = notes

    def __str__(self):
        return f"{super().__str__()} | Notes: {self._notes}"




class BirthdayRegistry:

    def __init__(self):
        self.contacts = []

    @classmethod
    def from_csv(cls, filename):
        registry = cls()
        with open(filename,'r') as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                name = row[0].strip()
                date = row[1].strip()
                if not cls.validate_name(name) or not cls.validate_date(date):
                    continue
                if len(row) > 2 and row[2].strip():
                    person = VIPContact(name, date, row[2].strip())
                else:
                    person = Person(name, date)
                registry.contacts.append(person)
        return registry


    @staticmethod
    def validate_name(name_str):
        if not isinstance(name_str, str):
            return False

        name = name_str.strip()
        if len(name) <= 3:
            return False

        if ' ' not in name:
            return False

        else:
            return True


    @staticmethod
    def validate_date(date_str):
        if not isinstance(date_str, str):
            return False

        try:
            datetime.strptime(date_str.strip(), '%m/%d/%Y')
            return True

        except ValueError:
            return False
        
