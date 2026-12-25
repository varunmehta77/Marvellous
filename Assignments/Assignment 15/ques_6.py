# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

import functools

Min = lambda x, y: x if x < y else y

def main():
    Numbers = [1, 2, 3, 4, 5]
    Result = functools.reduce(Min, Numbers)
    print("Minimum element :", Result)

if __name__ == "__main__":
    main()