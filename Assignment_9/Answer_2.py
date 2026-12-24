# Q2 : Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

# Input: 10 20
# Output: 20 is greater

def ChkGreater(no1, no2):
    if (no1 > no2):
        print(no1, "is greater than", no2)
    else:
        print(no2, "is greater than", no1)

ChkGreater(10, 20)

# output -> "20 is greater than 10"