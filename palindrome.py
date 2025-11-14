# palindrome.py
# Program to check if a given string is a palindrome (minimum 4 letters)

def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]

def main():
    user_input = input("Enter a string (at least 4 letters): ")

    # Input validation
    clean = user_input.replace(" ", "")
    if len(clean) < 4:
        print("Error: Enter at least 4 characters.")
        return

    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome.")
    else:
        print(f"'{user_input}' is not a palindrome.")

if __name__ == "__main__":
    main()
