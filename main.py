#! /usr/bin/env python3

import argparse


from bdpackage.registry import BirthdayRegistry


registry = BirthdayRegistry.from_csv('birthdays.csv')


#birthdays = get_birthdays()

#firstnames = []
#lastnames = []
#for full_name in birthdays:
    #first, last = full_name.split(" ", 1)
    #firstnames.append(first)
    #lastnames.append(last)
    
valid_firstnames = [contact.get_name().split()[0] for contact in registry.contacts]

valid_lastnames = [contact.get_name().split()[1] for contact in registry.contacts]

parser = argparse.ArgumentParser()
#parser.add_argument("--firstname", required=True, choices=firstnames, help="Choose only names contained in the bdmodule file")
#parser.add_argument("--lastname", required=True, choices=lastnames, help="Choose only surnmanes contained in the bdmodule fle")

parser.add_argument("--firstname", required=True, choices=valid_firstnames, help="Specify the first name of the contact (e.g., --firstname Albert)")
parser.add_argument("--lastname", required=True, choices=valid_lastnames, help="Specify the last name of the contact (e.g., --lastname Einstein)")


args = parser.parse_args()

contact = args.firstname + " " + args.lastname

for x in registry.contacts:
    if x.get_name() == contact:
        print(x.__str__())
        break
else:
    print('name not found')
        



