#Write a program to display data type, memory address and size in bytes of a variable entered by the user.

import sys

x = 10
y = "Akshay"

print(type(x))
print(type(y))
print(id(x))
print(id(y))
print(sys.getsizeof(x))
print(sys.getsizeof(y))