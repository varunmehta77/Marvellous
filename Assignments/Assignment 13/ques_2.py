# 2. Write a program which accepts radius of circle and prints area of circle.

def Area(Radius):
    return  3.14 * (Radius ** 2)

def main():
    Radius = float(input("Enter the radius : "))
    Result = Area(Radius)
    print(f"Area of the circle is: {Result}")

if __name__ == "__main__":
    main()
