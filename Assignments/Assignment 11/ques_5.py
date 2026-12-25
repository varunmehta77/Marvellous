# 5. Write a program which accepts one number and checks whether it is palindrome or not.

def IsPalindrome(No):
    OriginalNo = No
    Reverse = 0
    while No != 0:
        Reverse = (Reverse * 10) + (No % 10)  
        No //= 10
    return OriginalNo == Reverse    

def main():
    No = int(input("Enter number : "))
    Result = IsPalindrome(No)
    if Result:
        print("Palindrome")
    else:
        print("Not a palindrome")

if __name__ == "__main__":
    main()