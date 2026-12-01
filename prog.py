
from bdpackage.registry import Person

p = Person("Albert Einstein", "03/14/1879")
print(p.get_name())
print(p.get_birthday())

p.set_birthday("03/15/1879")
print(p.get_birthday())
print(p)

