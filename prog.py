
#from bdpackage.registry import Person, VIPContact

#p = Person("Albert Einstein", "03/14/1879")
#print(p.get_name())
#print(p.get_birthday())

#p.set_birthday("03/15/1879")
#print(p.get_birthday())
#print(p)

#p = Person("Edsger Dijkstra", "11/05/1930")
#print(p)

#vip = VIPContact("Tim Berners-Lee", "06/08/1955", "Inventor of the WWW")
#print(vip)

from bdpackage.registry import BirthdayRegistry

registry = BirthdayRegistry.from_csv("birthdays.csv")

print(len(registry.contacts))

for c in registry.contacts:
    print(c)


print(BirthdayRegistry.validate_name('Albert Eninstein'))
print(BirthdayRegistry.validate_name('Al'))
print(BirthdayRegistry.validate_name('Eninstein'))



print(BirthdayRegistry.validate_date('03/14/1879'))
print(BirthdayRegistry.validate_date('14-03-1879'))



