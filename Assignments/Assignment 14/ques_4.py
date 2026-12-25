# 4. Write a lambda function which accepts two numbers and returns minimum number.

Min = lambda x, y: x if x < y else y

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Result = Min(No1, No2)
    print("Minimum of the two numbers :", Result)

if __name__ == "__main__":
    main()