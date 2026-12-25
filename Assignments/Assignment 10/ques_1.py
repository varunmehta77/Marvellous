# 1. Write a program which accepts one number and prints multiplication table of that number.

def MultiplicationTable(No):
    for i in range(1, 11):
        print(No * i)

def main():
    No = int(input("Enter number : "))
    MultiplicationTable(No)

if __name__ == "__main__":
    main()