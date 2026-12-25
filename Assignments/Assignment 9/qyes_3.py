# 3. Write a program which accepts one number and prints square of that number.

def Square(No):
    return No * No

def main():
    No = int(input("Enter number : "))
    Result = Square(No)
    print(Result)

if __name__ == "__main__":
    main()