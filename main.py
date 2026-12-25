
from modules.sgpa import calculate_sgpa
from modules.cgpa import calculate_cgpa
from modules.attendance import predict_attendance
from modules.internal_marks import validate_marks


def show_about():

    print("\n================================")
    print("          ABOUT PROJECT")
    print("================================")
    
    print("Project: Campus Utility CLI")
    print("Version: 1.0")
    print("Language: Python")
    print("Platform: Command Line Interface")

    print("\nProject Features:")
    print("1. SGPA Calculator")
    print("2. CGPA Calculator")
    print("3. Attendance Predictor")
    print("4. Internal Marks Validator")

    print("\nPurpose:")
    print("A utility application designed")
    print("to help VTU engineering students.")

    print("================================")

def main():

    while True:

        print("\n================================")
        print("      CAMPUS UTILITY SYSTEM")
        print("================================")
        print("1. SGPA Calculator")
        print("2. CGPA Calculator")
        print("3. Attendance Predictor")
        print("4. Internal Marks Validator")
        print("5. About Project")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        try:

            if choice == "1":

                n = int(input("Enter number of subjects: "))

                if n <= 0:
                    print("Number of subjects must be positive")
                    continue

                subjects = []

                for i in range(n):

                    print(f"\nSubject {i + 1}")

                    credits = float(input("Enter credits: "))
                    grade = float(input("Enter grade point: "))

                    subjects.append((credits, grade))

                result = calculate_sgpa(subjects)

                print("\nYour SGPA is:", result)

            elif choice == "2":

                n = int(input("Enter number of semesters: "))

                if n <= 0:
                    print("Number of semesters must be positive")
                    continue

                semesters = []

                for i in range(n):

                    print(f"\nSemester {i + 1}")

                    credits = float(input("Enter semester credits: "))
                    sgpa = float(input("Enter SGPA: "))

                    semesters.append((credits, sgpa))

                result = calculate_cgpa(semesters)

                print("\nYour CGPA is:", result)

            elif choice == "3":

                attended = int(input("Classes attended: "))
                conducted = int(input("Classes conducted: "))
                upcoming = int(input("Upcoming classes: "))

                result = predict_attendance(
                    attended, conducted, upcoming
                )

                print("\nCurrent attendance:",
                      result["current"], "%")

                print("Projected attendance:",
                      result["projected"], "%")

                print("Eligible:", result["eligible"])

            elif choice == "4":

                obtained = float(input("Obtained marks: "))
                maximum = float(input("Maximum marks: "))

                result = validate_marks(obtained, maximum)

                if result:
                    print("Marks are VALID")
                else:
                    print("Marks are INVALID")

            elif choice == "5":

               show_about()

            elif choice == "6":

              print("Thank you for using Campus Utility System!")
              break
             
            else:

                print("Invalid choice. Please select 1 to 5.")

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":
    main()
