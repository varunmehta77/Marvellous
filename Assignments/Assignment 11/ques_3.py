# 3. Write a program which accepts one number and prints sum of digits.

def SumDigits(No):
    Sum = 0
    while No != 0:
        Sum += No % 10  
        No //= 10      
    return Sum

def main():
    No = int(input("Enter number : "))
    Result = SumDigits(No)
    print(Result)

if __name__ == "__main__":
    main()