# Q4: Write a program which accepts one number and prints that many numbers in reverse order.
#
#  Input: 5
#  Output: 5 4 3 2 1

def printRange(no):
   numbers = []   
   for i in range(1, no + 1):
      numbers.append(i)
   
   return numbers[::-1]

        
print(printRange(5))
# Output 5 4 3 2 1