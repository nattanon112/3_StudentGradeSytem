from grade_logic import make_student, extremes


def main():
    students = []
    while True:
        print("\n1. Add student\n2. Show results\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Name: ")
            raw = input("Scores (e.g. 80,90,85): ")
            try:
                scores = [float(part.strip()) for part in raw.split(",")]
                students.append(make_student(name, scores))
                print("Student added.")
            except ValueError as error:
                print("Error:", error)
        elif choice == "2":
            if not students:
                print("No students yet.")
                continue
            for s in students:
                print(s["name"], s["scores"], "Total:", s["total"],
                      f'Average: {s["average"]:.2f}', "Grade:", s["grade"])
            for label, group in extremes(students).items():
                print(label, ":", ", ".join(s["name"] for s in group))
        elif choice == "3":
            break
        else:
            print("Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
