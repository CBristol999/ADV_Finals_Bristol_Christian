#Updated for features

#Enrollment System Program

print("===Student Enrollment System===\n")

full_name = input("Enter Full Name: ")
address = input("Enter Address: ")
age = int(input("Enter Age: "))

print("\nAvailable Courses")
print("1. BS information Technology")
print("2. BS Computer Science")
print("3. BS Computer Engineering")

course_choice = int(input("select a course(1-3): "))

if course_choice == 1:
    course = "BS information Technology"
elif course_choice == 2:
    course = "BS Computer Science"
elif course_choice == 3:
    course = "BS Computer Engineering"
else:
    course = "Unknown Course"

subjects = []
num_subjects = int(input("\nEnter number of subjects to enroll: "))

for i in range(num_subjects):
    subject = input(f"Enter subject{i + 1}: ")
    subjects.append(subject)

rate_per_subject = 1500
total_payment = num_subjects * rate_per_subject

print("\n" + "=" * 40)
print("     ENROLLMENT SUMMARY")
print("=" * 40)

print(f"Student Name : {full_name}")
print(f"Address : {address}")
print(f"Age: {age}")
print(f"Course : {course}")

print("\nSubject Enrolled")
for subject in subjects:
    print(f"-{subject}")

print(f"\nRate per Subject : {rate_per_subject}")
print(f"Total Subejcts : {num_subjects}")
print(f"Total Payment : {total_payment}")
