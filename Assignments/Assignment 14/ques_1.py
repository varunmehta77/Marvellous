# 1. Write a lambda function which accepts one number and returns square of that number.

Square = lambda x: x ** 2

def main():
    num = int(input("Enter a number: "))
    result = Square(num)
    print("Square of the number:", result)

if __name__ == "__main__":
    main()  