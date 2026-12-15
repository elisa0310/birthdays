import unittest
import os
from bdpackage.registry import Person, VIPContact, BirthdayRegistry


class TestRegistryModule(unittest.TestCase):
    def setUp(self):
        self.temp_filename = "test_birthdays_temp.csv"

        with open(self.temp_filename, mode = 'w', encoding = "utf-8") as f:
                  f.write("Name, Birthday, Notes\n")
                  f.write("Ada Lovelace, 12/10/1815,\n")
                  f.write("Donald Trump, 06/14/1946, US President\n")
                  f.write("Albert, 03/14/1879,\n")
                  f.write("Tim Berners-Lee, invalid-date, Inventor\n")

    def tearDown(self):
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)

    def test_smoke_person_and_vip(self):
        p = Person("Edsger Dijkstra", "11/05/1930")
        self.assertEqual(p.get_name(), "Edsger Dijkstra")
        self.assertEqual(p.get_birthday(), "11/05/1930")
        self.assertEqual(str(p), "Edsger Dijkstra's birthday is 11/05/1930.")

           
        vip = VIPContact("Tim Berners-Lee", "06/08/1955", "Inventor of the WWW")
        self.assertEqual(vip.get_name(), "Tim Berners-Lee")
        self.assertEqual(vip.get_birthday(), "06/08/1955")
        self.assertEqual(vip.get_notes(), "Inventor of the WWW")
        self.assertEqual(str(vip), "Tim Berners-Lee's birthday is 06/08/1955. | Notes: Inventor of the WWW")


    def get_notes(self):
        return self._notes


    def test_static_validation_methods(self):
        self.assertTrue(BirthdayRegistry.validate_name("Albert Einstein"))
        self.assertTrue(BirthdayRegistry.validate_name("Tim Berners-Lee"))
        self.assertFalse(BirthdayRegistry.validate_name("Albert"))  
        self.assertFalse(BirthdayRegistry.validate_name("Al"))          
        self.assertFalse(BirthdayRegistry.validate_name("   "))         
        self.assertFalse(BirthdayRegistry.validate_name(123))           

        self.assertTrue(BirthdayRegistry.validate_date("03/14/1879"))
        self.assertFalse(BirthdayRegistry.validate_date("14-03-1879"))  
        self.assertFalse(BirthdayRegistry.validate_date("13/01/2000"))  
        self.assertFalse(BirthdayRegistry.validate_date("invalid-date"))
        self.assertFalse(BirthdayRegistry.validate_date(None))

    def test_csv_loading(self):
        registry = BirthdayRegistry.from_csv(self.temp_filename)

        self.assertEqual(len(registry.contacts), 2)

    
        ada = registry.contacts[0]
        self.assertEqual(ada.get_name(), "Ada Lovelace")
        self.assertEqual(ada.get_birthday(), "12/10/1815")
        self.assertIsInstance(ada, Person)
        self.assertNotIsInstance(ada, VIPContact)

        
        donald = registry.contacts[1]
        self.assertEqual(donald.get_name(), "Donald Trump")
        self.assertEqual(donald.get_birthday(), "06/14/1946")
        self.assertIsInstance(donald, VIPContact)
        self.assertEqual(donald.get_notes(), "US President")

        
        names = [c.get_name() for c in registry.contacts]
        self.assertNotIn("Albert", names)
        self.assertNotIn("Tim Berners-Lee", names)

        
