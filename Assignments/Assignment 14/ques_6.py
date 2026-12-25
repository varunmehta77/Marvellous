# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

IsOdd = lambda x: x % 2 != 0

def main():
    No = int(input("Enter a number: "))
    Result = IsOdd(No)
    print("Is the number odd? :", Result)

if __name__ == "__main__":
    main()