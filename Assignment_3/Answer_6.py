#   Q6: write a program to display
#       - Data-type
#       - Memory Address
#       - Size in bytes
#         of a variable entered by the user. 


import sys

def fun(var):
    print("type of variable :", type(var))
    print("Memory address of variable:", id(var))
    print("Size in bytes variable:", sys.getsizeof(var))

fun ('Test')