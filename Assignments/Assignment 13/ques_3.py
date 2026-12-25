# 3. Write a program which accepts one number and checks whether it is perfect number or not.

def IsPerfectNumber(No):
    if No <= 0:
        return "Please enter a positive integer."
    
    SumOfFactors = 0
    for i in range(1, No):
        if No % i == 0:
            SumOfFactors += i
            
    return SumOfFactors == No

def main():     
    try:
        num = int(input("Enter a positive integer: "))
        if IsPerfectNumber(num):
            print("Perfect number")
        else:
            print("Not a perfect number.")
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()