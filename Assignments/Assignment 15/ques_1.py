# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

Squares = lambda x: x ** 2

def main():
    Numbers = [1, 2, 3, 4, 5]
    Result = list(map(Squares, Numbers))
    print("Squares of the numbers :", Result)

if __name__ == "__main__":
    main()