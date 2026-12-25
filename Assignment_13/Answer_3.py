# Q3: Write a program which accepts one number and checks whether it is perfect number or not.

# Input: 6
# Output: Perfect Number

def chkPerfectNumber(no):
    if(no <= 1):
        return print("Not a perfect number")
    
    divisor_sum = 0
    for i in range(1, no):
        if (no % i == 0):
            divisor_sum += i

    if (divisor_sum == no):
        return print("Perfect Number")

    return print("Not a perfect number")
        
chkPerfectNumber(8)
# Output Perfect Number