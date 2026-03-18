name = input("Enter your name: ")
uni = input("Enter your school name:")
a = int(input("Enter your marks for Java: "))
b = int(input("Enter your marks for Python: "))
c = int(input("Enter your marks for C#: "))
d = int(input("Enter your marks for Life Skills: "))

total = a+b+c+d
percentage= total/4

if a < 40 or b < 40 or c < 40 or d < 40:
    result = "FAIL!"
    grade = "With Held**"
else:
    result = "Pass"
    if percentage >= 75:
        grade ="A"
    elif percentage >= 60:
        grade ="B"
    elif percentage >= 50:
        grade ="C"
    elif percentage >= 40:
        grade ="D"
    else:
        grade = "No Grade"


print("------Results------")
print("Name: ", name)
print("School:", uni)
print("Results:", result)
print("Grade: ", grade)
 

    
