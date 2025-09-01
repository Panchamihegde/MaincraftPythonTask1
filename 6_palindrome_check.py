# Palindrome Check
string = input("Enter a string: ")
string = string.replace(" ", "").lower()
reversed_string = string[::-1]
if string == reversed_string:
    print(f"'{string}' is a palindrome.")
else:
    print(f"'{string}' is not a palindrome.")

"""
Expected Output (Palindrome):

Enter a string: A man a plan a canal Panama
'amanaplanacanalpanama' is a palindrome.

Expected Output (Not Palindrome):

Enter a string: hello
'hello' is not a palindrome.
"""