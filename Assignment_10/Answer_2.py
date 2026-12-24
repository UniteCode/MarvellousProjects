# Q2 : Write a program which accepts one number and prints sum of first N natural numbers.

# Input: 5
# Output: 15


def sum(no):
    sum = 0
    for i in range(no):
        sum = sum + (i+1)
    print(sum)

sum(5)
# Output: 15
