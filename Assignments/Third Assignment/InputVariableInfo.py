import sys

name = input("Enter your name: ")

print("Data type is: ", type(name))
print("Memory address is: ", id(name))
print("Size without sys import is: ", name.__sizeof__())
print("Size with sys import is: ", sys.getsizeof(name))