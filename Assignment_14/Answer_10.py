# Q10. Write a lambda function which accepts three numbers and returns largest number.

# Input = 2, 8, 12
# Output = 12

largestNumber = lambda *args: max(args)

def main():
    print(largestNumber(2, 8, 12))

if __name__ == "__main__":
    main()

# Output = 12