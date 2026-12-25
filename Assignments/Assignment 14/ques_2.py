# 2. Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda x: x ** 3

def main():
    num = int(input("Enter a number: "))
    result = Cube(num)
    print("Cube of the number:", result)

if __name__ == "__main__":
    main()  
