import secrets
import string

def pwd_gen(len,upper_case,lower_case,numbers,symbols):
    characters = ""
    if upper_case:
        characters+=string.ascii_uppercase
    if lower_case:
        characters+=string.ascii_lowercase
    if numbers:
        characters+=string.digits
    if symbols:
        characters+=string.punctuation
    if not characters:
        return "no characters selected"

    pwd="".join(secrets.choice(characters)for _ in range(len))
    return pwd

def main():

    print("Welcome to the password generator!")
    length = int(input("Enter the desired password length: "))
    upper_case = input("Include uppercase letters? (y/n): ").lower() == 'y'
    lower_case = input("Include lowercase letters? (y/n): ").lower() == 'y'
    numbers = input("Include numbers? (y/n): ").lower() == 'y'
    symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = pwd_gen(length, upper_case, lower_case, numbers, symbols)
    print(f"Generated password: {password}")

if __name__ == "__main__":
    main()