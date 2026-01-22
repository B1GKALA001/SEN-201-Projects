# cgc.py

def add_course(courses):
    name = input("Enter course name: ")
    score = float(input("Enter score (0-100): "))
    courses[name] = score

def calculate_gpa(courses):
    if not courses:
        print("No courses added.")
        return
    average = sum(courses.values()) / len(courses)
    gpa = round(average / 20, 2)  # scale 0-100 to 0-5 GPA
    print(f"\nAverage Score: {average:.2f}")
    print(f"Calculated GPA: {gpa}")

def view_courses(courses):
    if not courses:
        print("No courses available.")
        return
    print("\nCourses and Scores:")
    for course, score in courses.items():
        print(f"{course}: {score}")

def main():
    courses = {}
    while True:
        print("\nCourse Grade Calculator")
        print("1. Add Course")
        print("2. View Courses")
        print("3. Calculate GPA")
        print("4. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_course(courses)
        elif choice == "2":
            view_courses(courses)
        elif choice == "3":
            calculate_gpa(courses)
        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
