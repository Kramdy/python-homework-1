def print_section(title: str) -> None:
    print(f"\n{title}")


# 1. Створіть функцію, яка підраховує кількість цифр у числі.
def count_digits(number: int) -> int:
    return len(str(abs(number)))


# 2. Користувач вводить рядок, необхідно отримати кількість повторень
# кожного слова в рядку. Ігноруємо коми, крапки.
def count_words(text: str) -> dict[str, int]:
    cleaned = text.translate(str.maketrans("", "", ".,"))
    words = cleaned.lower().split()
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


# 3. Створити список із цілих чисел. Відфільтрувати парні числа
# і вивести квадрати цих чисел, використовуючи map.
def even_squares(numbers: list[int]) -> list[int]:
    even_numbers = filter(lambda x: x % 2 == 0, numbers)
    return list(map(lambda x: x**2, even_numbers))


# 4. Створіть словник, у якому кожна пара — це студент і список його оцінок.
# Вивести по кожному студенту середній бал.
def student_averages(students: dict[str, list[int]]) -> dict[str, float]:
    return {
        student: sum(grades) / len(grades)
        for student, grades in students.items()
    }


# 4. Вивести студента з максимальною оцінкою.
def best_student(students: dict[str, list[int]]) -> tuple[str, int]:
    name, grades = max(students.items(), key=lambda item: max(item[1]))
    return name, max(grades)


# 5. Напишіть функцію, яка приймає рядок і повертає словник,
# де ключ — це символ рядка, а значення — кількість його повторень.
def char_count(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts


# 6. Створіть кортеж із кількох рядків і чисел. Напишіть функцію,
# яка повертає новий кортеж, що містить лише числа.
def numbers_only(values: tuple) -> tuple:
    return tuple(item for item in values if isinstance(item, (int, float)))


# 7. Напишіть функцію, яка приймає список рядків і повертає список,
# у якому рядки відсортовані за довжиною.
def sort_by_length(strings: list[str]) -> list[str]:
    return sorted(strings, key=len)


# 8. Створіть словник із даними про співробітників компанії
# і напишіть функцію, яка сортує співробітників за зарплатою.
def sort_employees_by_salary(
    employees: dict[str, dict[str, object]],
) -> list[tuple[str, dict[str, object]]]:
    return sorted(
        employees.items(),
        key=lambda item: item[1]["salary"],
    )


# 9. Використовуючи лямбда-вираз, створіть функцію,
# яка повертає найбільше з двох чисел.
max_of_two = lambda a, b: a if a > b else b


# 10. Напишіть функцію, яка знаходить усі унікальні елементи
# в списку і повертає їх у вигляді множини.
def unique_elements(items: list[int]) -> set[int]:
    return set(items)


# 11. Створіть словник, де ключі — це числа від 1 до 10,
# а значення — їхні квадрати.
def squares_dict() -> dict[int, int]:
    return {number: number**2 for number in range(1, 11)}


# 11. Напишіть функцію, яка знаходить суму всіх значень у словнику.
def sum_dict_values(data: dict[int, int]) -> int:
    return sum(data.values())


# 12. Напишіть функцію, яка приймає список чисел і повертає новий список,
# що містить лише ті числа, які більші за 10 і парні.
def greater_than_ten_and_even(numbers: list[int]) -> list[int]:
    return [number for number in numbers if number > 10 and number % 2 == 0]


# 13. Створіть кортеж із кількох чисел. Напишіть функцію,
# яка знаходить суму всіх чисел у кортежі.
def tuple_sum(values: tuple[int, ...]) -> int:
    return sum(values)


# 14. Напишіть лямбда-функцію, яка перевіряє, чи є число додатним.
is_positive = lambda number: number > 0


# 15. Створіть словник, у якому зберігаються імена людей і їхній вік.
# Напишіть функцію, яка приймає вік і повертає список імен людей, старших за цей вік.
def people_older_than(people: dict[str, int], age: int) -> list[str]:
    return [name for name, current_age in people.items() if current_age > age]


# 16. Створіть кортеж із чисел і напишіть функцію,
# яка знаходить найбільше і найменше значення в кортежі.
def tuple_min_max(values: tuple[int, ...]) -> tuple[int, int]:
    return min(values), max(values)


# 17. Використовуючи лямбда-вираз і функцію filter,
# знайдіть усі числа, які діляться на 3, у списку чисел.
def divisible_by_three(numbers: list[int]) -> list[int]:
    return list(filter(lambda x: x % 3 == 0, numbers))


# 18. Напишіть функцію, яка перетворює рядок у список кортежів,
# де кожен кортеж містить символ і його індекс у рядку.
def chars_with_indexes(text: str) -> list[tuple[str, int]]:
    return [(char, index) for index, char in enumerate(text)]


# 19. Напишіть генератор, який буде генерувати числа,
# що діляться на 3 або 5, починаючи з 1 і до заданої межі.
def divisible_by_3_or_5(limit: int):
    for number in range(1, limit + 1):
        if number % 3 == 0 or number % 5 == 0:
            yield number


# 20. Напишіть замикання, яке дозволяє викликати передану функцію
# не більше ніж n разів. Після перевищення ліміту має повертатися повідомлення.
def limit_calls(func, n: int):
    calls = 0

    def wrapper(*args, **kwargs):
        nonlocal calls
        if calls >= n:
            return f"Ліміт викликів вичерпано: {n}"
        calls += 1
        return func(*args, **kwargs)

    return wrapper


# 21. Створіть замикання, яке приймає список чисел і повертає функцію,
# що перевіряє, чи належить число цьому списку.
def membership_checker(numbers: list[int]):
    def check(number: int) -> bool:
        return number in numbers

    return check


# 22. Напишіть замикання, яке приймає шаблон рядка
# і повертає функцію, що форматує рядок за цим шаблоном.
def string_formatter(template: str):
    def formatter(*args, **kwargs) -> str:
        return template.format(*args, **kwargs)

    return formatter


def run_demo() -> None:
    print_section("1. Кількість цифр у числі")
    number = 777127
    print(f"{number} -> {count_digits(number)}")

    print_section("2. Кількість слів у рядку")
    text = "Привіт, світ. Привіт, пайтон, світ."
    for word, amount in count_words(text).items():
        print(f"{word}: {amount}")

    print_section("3. Парні числа та їх квадрати")
    numbers = [1, 2, 3, 4, 5, 6, 12, 15, 20]
    print(even_squares(numbers))

    print_section("4. Студенти та середній бал")
    students = {
        "Тетяна": [10, 11, 12],
        "Ольга": [9, 10, 11],
        "Олексій": [12, 12, 11],
        "Алекс": [8, 9, 10],
        "Олег": [11, 10, 12],
        "Анастасія": [12, 10, 12],
    }
    averages = student_averages(students)
    for student, average in averages.items():
        print(f"{student}: {average:.2f}")
    top_student, top_grade = best_student(students)
    print(f"Студент із максимальною оцінкою: {top_student} ({top_grade})")

    print_section("5. Кількість символів у рядку")
    sample_text = "кома, кома"
    print(char_count(sample_text))

    print_section("6. Кортеж лише з числами")
    mixed_tuple = ("Python", 10, "Web", 3.14, 7, "Code")
    print(numbers_only(mixed_tuple))

    print_section("7. Сортування рядків за довжиною")
    strings = ["python", "js", "backend", "web", "ai"]
    print(sort_by_length(strings))

    print_section("8. Співробітники IT-компанії")
    employees = {
        "Тетяна": {"position": "Frontend Developer", "salary": 1500},
        "Ольга": {"position": "QA Engineer", "salary": 1300},
        "Олексій": {"position": "Backend Developer", "salary": 1800},
        "Алекс": {"position": "DevOps Engineer", "salary": 1700},
        "Олег": {"position": "Project Manager", "salary": 1600},
        "Анастасія": {"position": "UI/UX Designer", "salary": 1400},
    }
    for name, info in sort_employees_by_salary(employees):
        print(f"{name}: {info['position']}, {info['salary']}")

    print_section("9. Найбільше з двох чисел")
    print(max_of_two(14, 27))

    print_section("10. Унікальні елементи")
    print(unique_elements([1, 2, 2, 3, 4, 4, 5, 5, 6]))

    print_section("11. Словник квадратів і сума значень")
    squares = squares_dict()
    print(squares)
    print(sum_dict_values(squares))

    print_section("12. Числа більші за 10 і парні")
    print(greater_than_ten_and_even([4, 11, 12, 13, 18, 21, 24, 8]))

    print_section("13. Сума чисел у кортежі")
    print(tuple_sum((4, 8, 12, 16)))

    print_section("14. Перевірка на додатне число")
    print(is_positive(9))
    print(is_positive(-2))

    print_section("15. Люди старші за заданий вік")
    ages = {
        "Тетяна": 21,
        "Ольга": 19,
        "Олексій": 24,
        "Алекс": 18,
        "Олег": 26,
        "Анастасія": 22,
    }
    print(people_older_than(ages, 20))

    print_section("16. Мінімум і максимум у кортежі")
    print(tuple_min_max((14, 3, 27, 9, 41, 6)))

    print_section("17. Числа, що діляться на 3")
    print(divisible_by_three([2, 3, 6, 8, 9, 12, 14, 18]))

    print_section("18. Символ і його індекс")
    print(chars_with_indexes("Python"))

    print_section("19. Генератор чисел, що діляться на 3 або 5")
    print(list(divisible_by_3_or_5(30)))

    print_section("20. Замикання з лімітом викликів")
    limited_sum = limit_calls(lambda a, b: a + b, 2)
    print(limited_sum(2, 3))
    print(limited_sum(5, 7))
    print(limited_sum(1, 1))

    print_section("21. Перевірка належності числа списку")
    checker = membership_checker([2, 4, 6, 8, 10])
    print(checker(6))
    print(checker(7))

    print_section("22. Форматування рядка за шаблоном")
    formatter = string_formatter("Привіт, {name}! Ти вивчаєш {course}.")
    print(formatter(name="Олег", course="Python"))

