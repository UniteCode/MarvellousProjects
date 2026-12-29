# Q2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

# Input = [1,2,3,4,5,6,7,8,9]
# Output = [2,4,6,8]

evenNumber = lambda no: no % 2 == 0

def main():
    numbersList = [1,2,3,4,5,6,7,8,9]
    result = list(filter(evenNumber, numbersList))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = [2,4,6,8]