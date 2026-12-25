# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

Length = lambda x: len(x) > 5

def main():
    Strings = ["Apple", "Banana", "Strawberry", "Kiwi", "Watermelon"]
    Result = list(filter(Length, Strings))
    print("Strings with length greater than 5 :", Result)

if __name__ == "__main__":
    main()