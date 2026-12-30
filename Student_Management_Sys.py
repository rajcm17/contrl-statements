student = {}

while True:
    print("\n======== -: Student Managament :- ========")
    print('1. Add Student')
    print('2. Display Student')
    print('3. Search Student')
    print('4. Update Student')
    print('5. Delete Student')
    print('6. Exit')

    choice = int(input("Enter your Choice:"))

    #1 adding student
    if choice == 1:
        roll_no = int(input("Enter sudent Roll No:"))
        if roll_no in student:
            print("Student Roll No already exist! Duplicate not allowed...")
        else:
            name = input("Enter the student name:")    
            age = int(input("Enter the student age:"))
            course = input("Enter the course:")
            marks = int(input("Enter the student marks:"))

            student[roll_no] = {
                "name" : name,
                "age" : age,
                "course" : course,
                "marks" : marks
                }
            print("Student added Successfully!!")

    #2. Display student records
    elif choice == 2:
        if not student:
            print("Student not Found")
        else:
            print("=====Student Record=====")
            for roll_no in student:
                
                print(f"Roll No: {roll_no}, S_Name: {student[roll_no]['name']}, S_age: {student[roll_no]['age']}, Course: {student[roll_no]['course']}, S_marks: {student[roll_no]['marks']}")

    #3.Search student using Roll_no
    elif choice == 3:
        roll_no = int(input("Enter the student Roll No:"))             
        if roll_no in student:
            print("=========Student Datails==========")
            print(f'Roll No: {roll_no}, S_Name: {name}, S_age: {age}, Course: {course}, S_marks: {marks}')
        else:
            print("Roll_No is not found!!")    

    # Update Student data 
    elif choice == 4:
        roll_no = int(input("Enter the Roll_No:"))        
        if roll_no in student:
            print("Please enter new data")
            student[roll_no]["name"] = input("Enter new name:")
            student[roll_no]["age"] = int(input("Enter the new age:"))
            student[roll_no]["course"] = input("Enter the course name:")
            student[roll_no]["marks"] = int(input("Enter the new marks"))
            print("New data will be updated")
        else:
            print("Student not found")    

    # 5.Delete student record
    elif choice ==5:
        roll_no = int(input("Enter the Roll_no to delete:"))        
        if roll_no in student:
            del student[roll_no]
            print("Student Record deleted successfull")
        else:
            print("Roll_No of student not found!!! ")    

    #6.Exit
    elif choice ==6:
        print("\nStudent Management System Logout successful")
        print("*--------Thank For using Management System-----*\n")     
        break   

    else:
        print("Invalid option")