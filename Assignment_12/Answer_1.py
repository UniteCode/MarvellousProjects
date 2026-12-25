# Q1: Write a program which accepts one character and checks whether it is vowel or consonant.

# Input: a
# Output: Vowel


def chkVowel(str):
    vowel = 'aeiou'
    for i in vowel:
        if (i == str.lower()):
            return print("Vowel")
            
    return print("consonant")
        
chkVowel("a")
# Output Vowel