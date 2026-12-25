# Q5: Write a program which accepts marks and displays grade.
#
#  Condition Example:
# ≥ 75 → Distinction
# ≥ 60 → First Class
# ≥ 50 → Second Class
# < 50 → Fail

def displayGrade(marks):
    
    if marks >= 75 and marks >= 61:
        print("Distinction")
    elif(marks >= 60 and marks >=51):
        print("First Class")
    elif(marks >= 50 and marks > 49):        
        print("Second Class")
    else:
        print("Fail")
        
displayGrade(75)
# Output Distinction