# Fibonacci Sequence
n = int(input("Enter the number of Fibonacci terms to generate: "))
a, b = 0, 1
if n <= 0:
    print("Please enter a positive integer.")
elif n == 1:
    print(f"The Fibonacci sequence up to {n} term is: {a}")
else:
    print(f"The Fibonacci sequence up to {n} terms is:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()  # For a new line after the sequence

"""
Expected Output:

Enter the number of Fibonacci terms to generate: 8
The Fibonacci sequence up to 8 terms is:
0 1 1 2 3 5 8 13
"""