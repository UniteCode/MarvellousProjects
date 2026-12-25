# Q3: Write a program which accepts one number and prints sum of digits.

# Input: 123
# Output: 6


def sumOfDigits(no):
    result = str(no)
    sum = 0
    for i in result:
        sum = sum + int(i)

    return sum

print(sumOfDigits(123))
# Output 6