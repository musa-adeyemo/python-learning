# Project: Student Management System

students = []
while True:
     print("=" * 35)
     print(f"{'STUDENT MANAGEMENT SYSTEM':^35}")
     print("=" * 35)
     print("\n1. Register a new Student.")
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
         student = {
             "Name": full_name,
             "Age": age,
             "Matriculation": matriculation_number,
             "Department": department,
             "Scores": scores
    }
         students.append(student)
         print("\nStudent registered successfully.")

     elif choice == 2:
         if not students:
             print("\nNo student registered yet.")

         else:
             count = 1
             for student in students:
                 print(f"\nStudent {count}")
                 print("-" * 30)
                 print(f"Name: {student['Name']}")
                 print(f"Age: {student['Age']}")
                 print(f"Matriculation: {student['Matriculation']}")
                 print(f"Department: {student['Department']}")
                 print(f"Scores: {student['Scores']}")
                 count +=1

     elif choice == 3:
         search_number = input("Enter matriculation number: ").strip().upper()
         found = False
         for student in students:
             if student["Matriculation"] in search_number:

                 print("\nSTUDENT FOUND!")
                 print(f"Name: {student['Name']}")
                 print(f"Age: {student['Age']}")
                 print(f"Matriculation: {student['Matriculation']}")
                 print(f"Department: {student['Department']}")
                 print(f"Scores: {student['Scores']}")

                 found = True
                 break

         if not found:
             print("\nStudent not found!")


     elif choice == 4:
         search_number = input("Enter matriculation number: ").strip().upper()
         found = False
         for student in students:
             if student["Matriculation"] in search_number:
                 found = True

                 print("\nSTUDENT FOUND!")
                 print(f"Name: {student['Name']}")
                 print(f"Age: {student['Age']}")
                 print(f"Department: {student['Department']}")
                 print(f"Scores: {student['Scores']}")

                 print("\nWhat would you like to update? ")
                 print("1. Name")
                 print("2. Age")
                 print("3. Department")
                 print("4. Scores")

                 update_choice = int(input("Enter your choice: "))

                 if update_choice == 1:
                     new_name = input("Enter a new name: ")
                     student["Name"] = new_name

                 if update_choice == 2:
                     age = input("Enter the correct age: : ")
                     student["Age"] = age

                 if update_choice == 3:
                     new_department = input("Whats the name of the new department>? : ")
                     student["Department"] = department
                 if update_choice == 3:
                     new_scores = []
                     for i in range(1, 6):
                         score = int(input(f"Enter your new score for scores{i}: "))
                         new_scores.append(score)

                     student["Scores"] = new_scores
             else:
                 print("Invalid update choice!")
                 break
             
             print("\nStudent information updated successfully!")
             break
     if not found:
         print("\n Student not found!")

     elif choice == 5:
         search_number = input("Enter matriculation number: ").strip().upper()
         found = False
         for student in students:
             if student["Matriculation"] in search_number:
                 found = True
                 print("\nSTUDENT FOUND!")
                 print(f"Name: {student['Name']}")
                 print(f"Age: {student['Age']}")
                 print(f"Department: {student['Department']}")
                 print(f"Scores: {student['Scores']}")

                 confirm = input("Are you sure you'll love to delete this student info?(yes/no) ").lower()
                 if confirm == "yes":
                     students.remove(student)
                     print("Student details deleted successfully.")

                 else:
                     print("\nDeletion of student details has been cancelled!!!")

                 break
         if not found:
             print("\nStudent not found!")

     elif choice == 6:
         search_number = input("Enter Matriculation number").strip().upper()
         found = False

         for student in students:
             if student['Matriculation'] == search_number:
                 found = True

                 print("\nSTUDENT FOUND!")
                 print(f"Name: {student['Name']}")
                 print(f"Matriculation: {student['Matriculation']}")

                 total = 0
                 for score in student['Scores']:
                     total +=score
                 average = total/len(student['scores'])

                 if average >= 70:
                     grade = "A"
                     remark = "Excellent"
                 elif average >= 60:
                     grade = "B"
                     remark = "Very Good"
                 elif average >= 50:
                     grade = "C"
                     remark = "Good"
                 elif average >= 45:
                     grade = "D"
                     remark = "Fair"
                 elif average >= 40:
                     grade = "E"
                     remark = "Pass"
                 else:
                     grade = "F"
                     remark = "Fail"

                 print("\nSTUDENT RESULT")
                 print("_" * 30)
                 print(f"Scores: {student['Scores']}")    
                 print(f"Total_Score: {total}")    
                 print(f"Average: {average:.2f}")    
                 print(f"Grade: {grade}")    
                 print(f"Remark: {remark}")

                 break
         if not found:
             print("\nStudent not found!")

     elif choice == 7:
         if not students:
             print("\nNo student registered yet.")
         else:
             total_students = len(students)
             passed = 0
             failed = 0
             class_total = 0
             highest_average = 0
             lowest_average = 100

             for student in students:
                 total = 0

                 for score in student["Scores"]:
                     total += score

                 average = total / len(student["Scores"])
                 class_total += average

                 if average >= 40:
                     passed += 1
                 else:
                     failed += 1

                 if average >= highest_average:
                     highest_average = average

                 if average < lowest_average:
                     lowest_average = average

             class_average = class_total / total_students

             print("\nCLASS STATISTICS")
             print("-" * 35)
             print(f"Total Students: {total_students}")
             print(f"Students passed: {passed}")
             print(f"Students Failed: {failed}")
             print(f"Highest Average: {highest_average:.2f}")
             print(f"Class Average: {class_average:.2f}")

     elif choice == 8:
         print("\nThank you for using Student Management System!")
         break
     else:
         print("\nThis feature has not been implemented yet, check back later.")
