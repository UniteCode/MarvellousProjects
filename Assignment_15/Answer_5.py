# Q5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

# Input = [5,2,6,4,1]
# Output = 6

from functools import reduce

maximumNumber = lambda no1, no2: no1 if no1 > no2 else no2

def main():
    numbersList = [5,2,6,4,1]
    result = reduce(maximumNumber, numbersList)
    
    print(result)

if __name__ == "__main__":
    main()

# Output = 6