#importing the Json file
import json

with open("student.json", "r") as file:
    students = json.load(file)
#creating a function to display the list of students
def display_students(students):
    for student in students:
                print(f"{student['L_Name']}, {student['F_Name']} : ID = {student['Student_ID']} , Email = {student['Email']}")
#displaying the original list of students
print ("this is the original list of students")
display_students(students)
#creating a new student dictionary and appending it to the list of students
new_student = {
    "F_Name": "Moustapha",
    "L_Name": "Dioume",
    "Student_ID": 78901,
    "Email": "mdioume@example.com"
}
#appending the new student to the list of students
students.append(new_student)
#displaying the updated list of students
print("\nThis is the updated list of students:")
display_students(students)
#writing the updated list of students back to the Json file
with open("student.json", "w") as file:
    json.dump(students, file, indent=4)
print("\nThe student.json file has been updated.")
