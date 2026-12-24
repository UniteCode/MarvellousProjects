# Q4 :  Write a program which accepts one number and prints cube of that number.
      
# Input: 5
# Output: 125

def getCube(no):
    result = 1;
    for i in range(3):
        result = result*no
        
    print("Cube of :", no, "is", result)


getCube(5)
# output -> "Cube of : 5 is 125"