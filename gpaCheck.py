#Kody Terew
#gpaCheck.py
#Will ask for a student's name as long as 'ZZZ' isn't entered it will continue and ask for GPA before returning if they made honor roll or dean's list, will continue until ZZZ is entered for student's last name
userLastName = input("Please enter student's last name: ")

while userLastName != "ZZZ":
    userFirstName = input(f"Please enter {userLastName}'s first name: ")
    userGPA = float(input("Please enter student's GPA: "))

    if userGPA >= 3.5:
        print(f"{userFirstName} {userLastName} has made the Dean's List.")
    elif userGPA >= 3.25:
        print(f"{userFirstName} {userLastName} has made the Honor Roll.")

    userLastName = input("Please enter new student's last name: ")