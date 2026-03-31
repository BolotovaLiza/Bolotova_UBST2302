groupmates = [
    {
        "name": "Елизавета",
        "surname": "Болотова",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Данильцев",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Михаил",
        "surname": "Соколовский",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Константин",
        "surname": "Александров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Вкитория",
        "surname": "Королева",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    }
]
def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    for student in students:
        print(
            student["name"].ljust(15),
            student["surname"].ljust(10),
            str(student["exams"]).ljust(30),
            str(student["marks"]).ljust(20)
        )

def filter_students_by_average(students, min_average):
    filtered_students = []
    for student in students:
        average = sum(student["marks"]) / len(student["marks"])
        if average >= min_average:
            filtered_students.append(student)
    return filtered_students

print("=" * 80)
print("Список всех студентов:")
print("=" * 80)
print_students(groupmates)

print("\n" + "=" * 80)
try:
    min_avg = float(input("Введите минимальный средний балл для фильтрации: "))
    print("=" * 80)
    
    filtered = filter_students_by_average(groupmates, min_avg)
    
    if filtered:
        print(f"\nСтуденты со средним баллом >= {min_avg}:")
        print_students(filtered)
    else:
        print(f"\nСтуденты со средним баллом >= {min_avg} не найдены.")
        
except ValueError:
    print("Ошибка: Пожалуйста, введите число.")