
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
