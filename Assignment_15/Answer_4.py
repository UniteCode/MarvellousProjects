# Q4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

# Input = [1,2,3,4,5]
# Output = 15

from functools import reduce

addition = lambda no1, no2: no1 + no2

def main():
    numbersList = [1,2,3,4,5]
    result = reduce(addition, numbersList)
    
    print(result)

if __name__ == "__main__":
    main()

# Output = 15