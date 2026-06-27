StuReportCard = ("Danyl Jopsy", "John Doe", "Jane Doe", 8, 8, 8, 90, 70, 100)

for x in StuReportCard:
    print(x, end = ' ')

#Unpacking now 
firststudent, secondstudent, thirdstudent, firststudentgrade, secondstudentgrade, thirdstudentgrade, firststudentmarks, secondstudentmarks, thirdstudentmarks = StuReportCard

while True: 
    choice = input(print("Which student's report card would you like to see? \n 1. for danyl, 2. for john doe, 3. for jane doe 4. to exit"))
    if choice == "1":
        print("Student Name : ", firststudent)
        print("Student Grade : ", firststudentgrade)
        print("Student Marks : ", firststudentmarks)
    elif choice == "2":
        print("Student Name : ", secondstudent)
        print("Student Grade : ", secondstudentgrade)
        print("Student Marks : ", secondstudentmarks)
    elif choice == "3":
        print("Student Name : ", thirdstudent)
        print("Student Grade : ", thirdstudentgrade)
        print("Student Marks : ", thirdstudentmarks)
    elif choice == "4":
        print("Have a good day.")
        break
    else:
        print("Please enter a valid number.")