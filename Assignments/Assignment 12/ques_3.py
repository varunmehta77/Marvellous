# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.   
from ArithmaticOperations import *
    
def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))
    print("Addition:", Addition(A, B))
    print("Subtraction:", Subtraction(A, B))
    print("Multiplication:", Multiplication(A, B))
    print("Division:", Division(A, B))

if __name__ == "__main__":
    main()