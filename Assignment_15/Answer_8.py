# Q8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

# Input = [10, 15, 18, 30]
# Output = [15, 30]


divisible = lambda no: no % 3 == 0 and no % 5 == 0

def main():
    numbers = [10, 15, 18, 30]
    result = list(filter(divisible, numbers))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = [15, 30]