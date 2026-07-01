## Mini Project: Student Record Management System (Last time chesina projectki advancement)
#Build a console application with the following features:
#1. Add a student
#2. View all students
#3. Search a student by name
#4. Count the total number of students
#5. Save all records to students.txt
#6. Handle file-not-found errors gracefully
#Hint: Use with open() for all file operations

#1. Add student
def add_student():
    name = input("Enter Student Name : ")
    course = input("Enter Course : ")
    cgpa = input("Enter CGPA : ")
    with open("spark.txt", "a") as file:
        file.write(f"{name},{course},{cgpa}\n")
    print("\nStudent Added Successfully.\n")
add_student()

# #2. View all students
def view_students():
    try:
        with open("spark.txt", "r") as file:
            data = file.readlines()
            if len(data) == 0:
                print("\nNo Student Records Dorakaledhu\n")
                return
        for student in data:
            name, course, cgpa = student.strip().split(",")
            print(f"Name   : {name}")
            print(f"Course : {course}")
            print(f"CgPA   : {cgpa}")
            print("-" * 30)
    except FileNotFoundError:
        print("\nspark.txt does not exist\n")
view_students()

# #3. Search a student by name
def search_student():
    search = input("Enter Student Name : ")
    found = False
    try:
        with open("spark.txt", "r") as file:
            for student in file:
                name, course, cgpa = student.strip().split(",")
                if name.lower() == search.lower():
                    print("\nStudent Found")
                    print(f"SweetName : {name}")
                    print(f"Course : {course}")
                    print(f"CGPA   : {cgpa}")
                    found = True
                    break
            if not found:
                print("\nStudent Kanipiyaledhu")
    except FileNotFoundError:
        print("\nFile kanipiyaledhu")    
search_student()                     

 #4.Count the total number of students
def count_students():
    try:
        with open("spark.txt", "r") as file:
            students = file.readlines()
            print("\nTotal Students :", len(students))

    except FileNotFoundError:
        print("\nFile Not found man")

#  # Step 5: Main Menu
while True:
    print("\n==STUDENT MANAGEMENT SYSTEM Build cheyandi Intern/SPARK folkss ====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Count Student")
    print("5. Exit")

    choice = input("\nEnter Choice : ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        count_students()
    elif choice == "5":
        print("\nThank You")
        break
    else:
        print("\nInvalid Choice")