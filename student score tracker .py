import json

students = {}


def load_data():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except:
        students = {}


def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file)

def add_student():
    name = input("Enter student name: ")
    score = float(input("Enter score: "))
    students[name] = score

def view_students():
    if not students:
        print("No records found.")
    for name, score in students.items():
        print(f"{name}: {score}")

def update_student():
    name = input("Enter student name: ")
    if name in students:
        score = float(input("Enter new score: "))
        students[name] = score
    else:
        print("Student not found.")

def delete_student():
    name = input("Enter student name to delete: ")
    if name in students:
        del students[name]

def statistics():
    if not students:
        print("No data.")
        return
    scores = list(students.values())
    print("Average:", sum(scores) / len(scores))
    print("Highest:", max(scores))
    print("Lowest:", min(scores))

def main():
    load_data()
    while True:
        print("\n1.Add 2.View 3.Update 4.Delete 5.Stats 6.Save & Exit")
        choice = input("Choose: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            statistics()
        elif choice == "6":
            save_data()
            break

main()



