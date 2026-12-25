# 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.
Even = lambda x: x % 2 == 0

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    Result = len(list(filter(Even, Numbers)))
    print("Count of even numbers :", Result)

if __name__ == "__main__":
    main()