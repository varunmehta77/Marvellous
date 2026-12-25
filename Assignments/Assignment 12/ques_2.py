# 2. Write a program which accepts one number and prints its factors.

def Factors(num):
    if num <= 0:
        return "Please enter a positive integer."
    
    factors = []
    for i in range(1, num + 1):
        if num % i == 0:
            factors.append(i)
    return factors  

def main():
    try:
        num = int(input("Enter a positive integer: "))
        result = Factors(num)
        print(result)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()