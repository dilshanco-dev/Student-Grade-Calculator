def calculate_grade(average):
    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 55:
        return "C"
    elif average >= 35:
        return "S"
    else:
        return "F"
    
total = 0

for subject in range(1, 6):
    marks = int(input(f"Enter Your Marks{ subject}"))
    
    while marks < 0 or marks > 100:
        print("Invalid Marks")
        marks = int(input(f"Enter Your Marks {subject}"))
        
        total += marks
        
        grade = calculate_grade(average) 
        
    average = total / 5
    if average >= 35:
        status = "Pass"
        
    else:
        status = "fail"
        
        
print("Result")
print("total marks",total)
print("Average Marks", average)
print("Grade", grade)
print("Status", status)
         