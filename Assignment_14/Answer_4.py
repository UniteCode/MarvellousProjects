# Q4. Write a lambda function which accepts two numbers and returns minimum number.

# Input = 21, 20
# Output = 20

minNumber = lambda no1, no2 : min(no1, no2)

def main():
    print(minNumber(21, 20))

if __name__ == "__main__":
    main()

# Output = 20