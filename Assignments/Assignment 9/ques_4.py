# 4. Write a program which accepts one number and prints cube of that number.

def Cube(No):
    return No * No * No

def main():
    No = int(input("Enter number : "))
    Result = Cube(No)
    print("Cube of ",No," is : ",Result)

if __name__ == "__main__":
    main()