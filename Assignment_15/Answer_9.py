# Q9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

# Input = [1, 2, 3, 4]
# Output = 24

from functools import reduce

multiply = lambda no1, no2 : no1*no2

def main():
    numbers = [1, 2, 3, 4]
    result = reduce(multiply, numbers)
    
    print(result)

if __name__ == "__main__":
    main()

# Output = 24