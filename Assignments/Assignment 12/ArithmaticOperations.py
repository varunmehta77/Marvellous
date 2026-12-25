# Source Module: ArithmaticOperations

def Addition(A, B):
    return A + B

def Subtraction(A, B):
    return A - B

def Multiplication(A, B):
    return A * B

def Division(A, B):
    if B == 0:
        return "Error: Division by zero is not allowed."
    return A / B