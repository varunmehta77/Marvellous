# 1. Write a program which accepts length and width of rectangle and prints area.

def Area(Length, Width):
    return Length * Width

def main():
    Length = int(input("Enter the length of the rectangle: "))
    Width = int(input("Enter the width of the rectangle: "))

    Result = Area(Length, Width)
    print(f"The area of the rectangle is: {Result}")

if __name__ == "__main__":
    main()