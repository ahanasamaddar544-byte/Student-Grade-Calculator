print("================================")
print("     STUDENT GRADE CALCULATOR")
print("================================")

name = input("Enter student name: ")

python = float(input("Enter Python marks: "))
java = float(input("Enter Java marks: "))
c = float(input("Enter C Programming marks: "))

total = python + java + c
percentage = total / 3

print("\n========== RESULT ==========")

print("Student Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    print("Grade: A+")
elif percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 40:
    print("Grade: D")
else:
    print("Grade: F")

if percentage >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")

print("============================")
