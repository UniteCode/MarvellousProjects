# Q5 :  Write a program which accepts one number and checks whether it is divisible by 3 and 5

# Input: 15
# Output: Divisible by 3 and 5
      
def chkDivisible(no):
    result = no % 3 == 0 and no % 5 == 0

    if result:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")
        
chkDivisible(15)
# output -> "Divisible by 3 and 5"