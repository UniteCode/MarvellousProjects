# Q6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

# Input = [5,2,1,6,4]
# Output = 1

from functools import reduce

maximumNumber = lambda no1, no2: no1 if no1 < no2 else no2

def main():
    numbersList = [5,2,1,6,4]
    result = reduce(maximumNumber, numbersList)
    
    print(result)

if __name__ == "__main__":
    main()

# Output = 1