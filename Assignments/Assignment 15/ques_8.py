# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

DivisibleBy3And5 = lambda x: x % 3 == 0 and x % 5 == 0

def main():
    Numbers = [15, 30, 45, 60, 75, 90]
    Result = list(filter(DivisibleBy3And5, Numbers))
    print("Numbers divisible by both 3 and 5 :", Result)

if __name__ == "__main__":
    main()