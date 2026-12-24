# Q5 : Write a program which accepts one number and prints all odd numbers till that number.

# Input: 10
# Output: 1 3 5 7 9

def printOdd(no):
    for i in range(1, no):
        if i % 2 != 0: 
            print(i)
    
printOdd(10)
# Output: 1 3 5 7 9