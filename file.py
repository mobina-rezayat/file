try:
    file = open("students.txt", "w")
    file.write("Sara\n")
    file.write("Ali\n")
    file.write("Reza\n")
    file.write("Mina\n")

    file.close()
    file = open("students.txt", "r")
    students = file.readlines()
    print("Student names:")

    for student in students:
        print(student.strip())

    print("Number of students:", len(students))

    file.close()

except FileNotFoundError:
    print("Error: File not found!")

except PermissionError:
    print("Error: Permission denied!")

except Exception as e:
    print("An error occurred:", e)