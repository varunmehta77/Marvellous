# 1. Write a program which accepts one character and checks whether it is vowel or consonant.

def check_character(char):
    vowels = 'aeiouAEIOU'
    if len(char) != 1 or not char.isalpha():
        return "Please enter a single alphabet character."
    
    if char in vowels:
        return "Vowel"
    else:
        return "Consonant"

def main():
    char = input("Enter a character: ")
    result = check_character(char)
    print(result)

if __name__ == "__main__":
    main()