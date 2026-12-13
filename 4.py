grades = {}

while True:
    print("1.Add student  2.Add grade  3.Show student  4.Show all  5.Average  0.Exit")
    choice = input("Choice: ")

    if choice == "1":
        name = input("Student name: ")
        if name in grades:
            print("Exists.")
        else:
            grades[name] = {}
            print("Added.")

    elif choice == "2":
        name = input("Student name: ")
        if name in grades:
            lesson = input("Lesson: ")
            grades[name][lesson] = float(input("Score: "))
            print("Grade added.")
        else:
            print("Not found.")

    elif choice == "3":
        name = input("Student name: ")
        if name in grades:
            for lesson, score in grades[name].items():
                print(lesson, "->", score)
        else:
            print("Not found.")

    elif choice == "4":
        for name in grades:
            print(name)
            for lesson, score in grades[name].items():
                print(" ", lesson, "->", score)

    elif choice == "5":
        for name in grades:
            if grades[name]:
                total = 0
                for lesson, score in grades[name].items():
                    total = total + score
                print(name, "-> average:", total / len(grades[name]))

    elif choice == "0":
        break

    else:
        print("Invalid.")