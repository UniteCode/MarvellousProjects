# Q3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

# Input = [1,2,3,4,5,6,7,8,9]
# Output = [1,3,5,7,9]

oddNumber = lambda no: no % 2 != 0

def main():
    numbersList = [1,2,3,4,5,6,7,8,9]
    result = list(filter(oddNumber, numbersList))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = [1,3,5,7,9]