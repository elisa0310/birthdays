
from bdpackage.registry import Person, VIPContact

p = Person("Albert Einstein", "03/14/1879")
print(p.get_name())
print(p.get_birthday())

p.set_birthday("03/15/1879")
print(p.get_birthday())
print(p)

p = Person("Edsger Dijkstra", "11/05/1930")
print(p)

vip = VIPContact("Tim Berners-Lee", "06/08/1955", "Inventor of the WWW")
print(vip)


