# 2. Write a program which accepts one number and prints count of digits in that number.

def CountDigits(No):
    Count = 0
    while No != 0:
        Count += 1
        No //= 10    # It uses floor division to remove the last digit from the number
    return Count

def main():
    No = int(input("Enter number : "))
    Result = CountDigits(No)
    print(Result)

if __name__ == "__main__":
    main()