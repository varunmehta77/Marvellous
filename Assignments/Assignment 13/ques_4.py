# 4. Write a program which accepts one number and prints binary equivalent.

def Binary(num):
    if num < 0:
        print("Please enter a non-negative integer.")
        return
    
    binary = ""
    if num == 0:
        binary = "0"
    else:
        while num > 0:
            binary = str(num % 2) + binary
            num //= 2
            
    return binary

def main():
    try:
        num = int(input("Enter a number: "))
        Result= Binary(num)
        print("Binary equivalent:", Result)

    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()