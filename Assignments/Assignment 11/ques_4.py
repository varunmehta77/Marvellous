# 4. Write a program which accepts one number and prints reverse of that number.

def ReverseNumber(No):
    Reverse = 0
    while No != 0:
        Reverse = (Reverse * 10) + (No % 10)  
        No //= 10
    return Reverse      

def main():
    No = int(input("Enter number : "))
    Result = ReverseNumber(No)
    print(Result)   

if __name__ == "__main__":
    main()  