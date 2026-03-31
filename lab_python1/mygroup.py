groupmates = [
    {
        "name": "Захар",
        "surname": "Агарков",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Константин",
        "surname": "Александров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Вячеслав",
        "surname": "Бирюков",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Елизавета",
        "surname": "Болотова",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Грачёв",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [3, 4, 3]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    print("-" * 75)
    for student in students:
        print(student["name"].ljust(15), 
              student["surname"].ljust(10),
              str(student["exams"]).ljust(30),
              str(student["marks"]).ljust(20))

def filter_students_by_average(students, min_average):
    filtered_students = []
    for student in students:
        average_mark = sum(student["marks"]) / len(student["marks"])
        if average_mark >= min_average:
            filtered_students.append(student)
    return filtered_students

print("\nСписок всех студентов\n")
print_students(groupmates)

print("\n" + "=" * 50)
min_avg = float(input("\nВведите средний балл: "))

filtered = filter_students_by_average(groupmates, min_avg)

print(f"\nСтуденты со средним баллом >= {min_avg}\n")
if filtered:
    print_students(filtered)
else:
    print("Студенты не найдены.")
