# Program to check if a given string is a palindrome

string = input("Enter a string: ")

# Remove spaces and convert to lowercase for accurate comparison
cleaned_string = string.replace(" ", "").lower()

# Check palindrome
if cleaned_string == cleaned_string[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
