# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

import functools

Add = lambda x, y: x + y

def main():
    Numbers = [1, 2, 3, 4, 5]
    Result = functools.reduce(Add, Numbers)
    print("Addition of all elements :", Result)

if __name__ == "__main__":
    main()