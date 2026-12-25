# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

import functools

Max = lambda x, y: x if x > y else y

def main(): 
    Numbers = [1, 2, 3, 4, 5]
    Result = functools.reduce(Max, Numbers)
    print("Maximum element :", Result)

if __name__ == "__main__":
    main()