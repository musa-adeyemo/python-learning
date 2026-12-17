# Project: Student Management System

students = []
while True:
     print("=" * 35)
     print(f"{'STUDENT MANAGEMENT SYSTEM':^35}")
     print("=" * 35)
     print("\n1. Register a new system")
     print("2. View all students")
     print("3. Search for a student")
     print("4. Update student information")
     print("5. Delete a student")
     print("6. Calculate student results")
     print("7. Display class Statistics")
     print("8. Exit")
     choice = int(input("Enter the number of your choice: "))

     if choice == 1:
         full_name = input("Enter your full name: ")
         age = int(input("Enter your age: "))
         matriculation_number = input("Enter your matriculation number: ").strip().upper()
         department = input("Enter your department: ")
         scores = []
         for i in range(1,6):
             score = int(input(f"Enter score for course{i}: "))
             scores.append(score)
            #  print(scores)
         student = {
             "Name": full_name,
             "Age": age,
             "Matriculation": matriculation_number,
             "Department": department,
             "Scores": scores
    }
         students.append(student)
         print("\nStudent registered successfully.")

     elif choice  == 2:
         if not students:
             print("No student has been registered.")

         else:
             count = 1
             for student in students:
                 print(f"\nStudent {count}")
                 print(f"Name = {student['Name']}")
                 print(f"Age: {student['Age']}")
                 print(f"Matriculation_No: {student['Matriculation']}")
                 print(f"Department: {student['Department']}")
                 print(f"Score: {student['Scores']}")
                #  for score in student['Scores']:
                #      print(score)
                 count += 1
         elif choice == 3:    

     elif choice == 8:
         print("\nThank you for using Student Management System!")
         break
for student in students:
    print(f"Student Matriculation Number: {student['Matriculation']}")
    print("Student Matriculation Number:", student['Matriculation'])
