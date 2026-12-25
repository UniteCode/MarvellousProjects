# Q4: Write a program which accepts one number and prints reverse of that number.

# Input: 123
# Output: 321

reverseNumber = str(123)
print(reverseNumber[::-1])
# Output 321


# Approch with loop 
# def reverseNumber(no):
#     result = str(no)
#     loopStart = len(result)-1

#     for i in range(loopStart, -1, -1):
#         print(result[i])

# reverseNumber(123)
# Output 321