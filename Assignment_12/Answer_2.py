# Q2: Write a program which accepts one number and prints its factors.

# Input: 12
# Output: 1 2 3 4 6 12

def prtFactors(no):
   factors = []
   
   for i in range(1, no + 1):
         if no % i == 0:
                  factors.append(i)
   return factors

        
print(prtFactors(9))
# Output 1 2 3 4 6 12