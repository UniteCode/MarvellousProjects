# Q5: Write a program which accepts one number and checks whether it is palindrome or not.

# Input: 121
# Output: Palindrome


number = 121
originalNumber = str(number)
reverseNumber = originalNumber[::-1]

if (originalNumber == reverseNumber):
    print("Palindrome")
else: 
    print("Not a Palindrome")

#Output Palindrome 


# Approch with loop 
number = 121
# def chkPalindrome(no):
#     originalNumber = str(number)
#     reverseNumber = ""
#     loopStart = len(originalNumber)-1)

#     for i in range(loopStart, -1, -1):
#         reverseNumber = reverseNumber + originalNumber[i]
    
#     if (originalNumber == reverseNumber):
#         print("Palindrome")
#     else: 
#         print("Not a Palindrome")

# chkPalindrome(number)
# Output Palindrome