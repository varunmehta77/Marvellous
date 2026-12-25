# 5. Write a program which accepts marks and displays grade.

def Grade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    elif Marks < 50:
        return "Fail"
    else:
        return "Fail"

def main():
    Marks = float(input("Enter the marks: "))
    Result = Grade(Marks)
    print(Result)    

if __name__ == "__main__":
    main()