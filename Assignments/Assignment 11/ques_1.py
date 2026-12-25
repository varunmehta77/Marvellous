# 1. Write a program which accepts one number and checks whether it is prime or not.

def CheckPrime(No):
    if No <= 1:
        return False
    i = 2
    while i * i <= No:
        if No % i == 0:
            return False
        i += 1
    return True

def main():
    No = int(input("Enter number : "))
    Result = CheckPrime(No)
    if Result:
        print("Prime number")
    else:
        print("Not a prime number")

if __name__ == "__main__":
    main()