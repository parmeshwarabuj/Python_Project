student_name=input("Enter Student Name: ")

math_marks=float(input("Enter Math Marks: "))
science_marks=float(input("Enter Science Marks: "))
english_marks=float(input("Enter English Marks: "))

total_marks=math_marks + science_marks + english_marks
average_marks=total_marks/3

print("Student Name:", student_name)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)
