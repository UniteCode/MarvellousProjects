# Q5. Write a lambda function which accepts one number and returns True if number is even otherwise False.

# Input = 20, 3
# Output = True, False

chkEven = lambda no: no % 2 == 0 if True else False

def main():
    print(chkEven(20))

if __name__ == "__main__":
    main()

# Output = True