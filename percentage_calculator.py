# Student Marks Percentage Calculator

print("Student Percentage Calculator")

math = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))
computer = int(input("Enter Computer marks: "))
history = int(input("Enter History marks: "))

total = math + science + english + computer + history
percentage = total / 5

print("Total Marks:", total)
print("Percentage:", percentage)
