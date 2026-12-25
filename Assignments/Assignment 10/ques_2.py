# 2. Write a program which accepts one number and prints sum of first N natural numbers.

def SumOfNaturalNumbers(No):
    Sum = 0
    for i in range(1, No + 1):
        Sum = Sum + i
    return Sum

def main():
    N = int(input("Enter number : "))
    Result = SumOfNaturalNumbers(N)
    print(Result)

if __name__ == "__main__":
    main()