# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

import functools

Product = lambda x, y: x * y

def main():
    Numbers = [1, 2, 3, 4, 5]
    Result = functools.reduce(Product, Numbers)
    print("Product of all elements :", Result)

if __name__ == "__main__":
    main()