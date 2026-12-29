# Q7. Write a lambda function which accepts one number and returns True if divisible by 5.

# Input = 5, 15, 20
# Output = True

divisibleByFive = lambda no: no % 5 == 0 if True else False

def main():
    print(divisibleByFive(15))

if __name__ == "__main__":
    main()

# Output = True