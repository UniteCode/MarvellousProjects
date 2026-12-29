# Q1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

# Input = [1,2,3,4,5]
# Output = [1,4,9,16,25]

squareNumber = lambda no: no*no

def main():
    numbersList = [1,2,3,4,5]
    result = list(map(squareNumber, numbersList))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = [1,4,9,16,25]