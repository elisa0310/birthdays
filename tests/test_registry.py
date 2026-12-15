import unittest
import os
import Person
import VIPContact
import BirthdayRegistry from bdpackage.registry


class TestRegistryModule(unittest.TestCase):
    def setUp(self):
        self.temp_filename = "test_birthdays_temp.csv"

        with open(self.temp_filename, mode = 'w', encoding = "utf-8" as f:
                  f.write("Name, Birthday, Notes\n")
                  f.write("Ada Lovelace, 12/10/1815, \n")
                  f.write("Donald Trump, 06/14/1946, US President \n")
                  f.write("Albert, 03/14/1879, \n")
                  f.write("Tim Berners-Lee, invalid-date, Inventor\n")

    def tearDown(self):
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)
