# Q7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

# Input = ["Ajay", "Ananya", "Om", "Priyank", "Ravi", "Siddharth"]
# Output = ['Ananya', 'Priyank', 'Siddharth']


strWithFiveChar = lambda str: len(str) > 5

def main():
    names = ["Ajay", "Ananya", "Om", "Priyank", "Ravi", "Siddharth"]
    result = list(filter(strWithFiveChar, names))
    
    print(result)

if __name__ == "__main__":
    main()

# Output = ['Ananya', 'Priyank', 'Siddharth']