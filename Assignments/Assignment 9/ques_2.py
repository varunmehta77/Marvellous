# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(No1, No2):
    if No1 > No2:
        return No1
    else:
        return No2

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    Result = ChkGreater(No1, No2)
    print(Result ,"is greater")

if __name__ == "__main__":
    main()