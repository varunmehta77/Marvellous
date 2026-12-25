# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.

IsEven = lambda x: x % 2 == 0

def main():
    No = int(input("Enter a number: "))
    Result = IsEven(No)
    print("Is the number even? :", Result)

if __name__ == "__main__":
    main()