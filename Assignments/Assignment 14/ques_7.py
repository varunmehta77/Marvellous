# 7. Write a lambda function which accepts one number and returns True if divisible by 5.

IsDivisibleBy5 = lambda x: x % 5 == 0

def main():
    No = int(input("Enter a number: "))
    Result = IsDivisibleBy5(No)
    print("Is the number divisible by 5? :", Result)

if __name__ == "__main__":
    main()