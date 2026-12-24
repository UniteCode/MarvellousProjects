# Q3 : Write a program which accepts one number and prints factorial of that number.

# Input: 5
# Output: 120

def factorial(no):
    if (no == 0):
        return 1
    else:
        return no * factorial(no-1)

print(factorial(5))
# Output: 120
