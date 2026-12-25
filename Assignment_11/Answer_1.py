# Q1: Write a program which accepts one number and checks whether it is prime or not.

# Input: 11
# Output: Prime Number


def chkPrime(no):
    if(no <= 1):
        return print(no, "Not Prime Number")

    for i in range(2, no):
        if(no % i == 0):
            return print(no, "Not Prime Number")

    
    return print(no, "Prime Number")

chkPrime(11)
# Output 11 Prime Number