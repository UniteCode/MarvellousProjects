# Q4: Write a program which accepts one number and prints that many numbers starting from 1.
#
# Input: 5
# Output: 1 2 3 4 5

def printRange(no):
   numbers = []   
   for i in range(1, no + 1):
      numbers.append(i)
   
   return numbers

        
print(printRange(5))
# Output 1 2 3 4 5