print("Updated Version of Enrollemnt System")

name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = input("Enter Age: ")

courses = ["BSIT", "BSCpe", "BSCS"]
subjects = ["NAC", "ADT", "SAM", "SOE"]

print("\nCourses:")
for i, course in enumerate(courses, 1):
	print(f"{i}. {course}")

course_choice = int(input("Select course number:"))
selected_course = course[course_choice - 1]

print("\nAvailable Subjects:")
for i, subject in enumerate(subjects, 1):
        print(f"{i}. {subject}")

num_subjects = int(input("How many subjects will you enroll? "))

rate = 1500
total = num_subjects * rate

print("\nEnrollment Summary")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Subjects:", num_subjects)
print("Total Payment:", total)
