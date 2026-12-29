# Q6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

# Input = 3, 6
# Output = True, False

chkOdd = lambda no: no % 2 != 0 if True else False

def main():
    print(chkOdd(3))

if __name__ == "__main__":
    main()

# Output = True