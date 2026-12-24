# Q1 : Write a program which accepts one number and prints multiplication table of that number.

# Input: 4
# Output: 4 8 12 16 20 24 28 32 36 40

def multiplicationTable(no):

    for i in range(10):
        print(no*(i+1))

multiplicationTable(4)

# Output: 4 8 12 16 20 24 28 32 36 40