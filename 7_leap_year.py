# Leap Year Check
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

"""
Expected Output (Leap Year):

Enter a year: 2024
2024 is a leap year.

Expected Output (Not a Leap Year):

Enter a year: 2023
2023 is not a leap year.
"""