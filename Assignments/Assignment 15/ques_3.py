# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

Odd = lambda x: x % 2 != 0

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    Result = list(filter(Odd, Numbers))
    print("Odd numbers :", Result)

if __name__ == "__main__":
    main()