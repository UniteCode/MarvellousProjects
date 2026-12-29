# Q10.Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

# Input = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Output = 5


countOfEvenNos = lambda no : no % 2 == 0

def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = len(list(filter(countOfEvenNos, numbers)))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = 5