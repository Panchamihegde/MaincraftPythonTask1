# Armstrong Number
num_str = input("Enter a number: ")
power = len(num_str)
sum_of_powers = 0
for digit in num_str:
    sum_of_powers += int(digit) ** power
if sum_of_powers == int(num_str):
    print(f"{num_str} is an Armstrong number.")
else:
    print(f"{num_str} is not an Armstrong number.")

"""
Expected Output:

Enter a number: 153
153 is an Armstrong number.
"""