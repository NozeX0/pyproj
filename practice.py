from collections import Counter
from typing import Any, Callable, Iterable


def count_digits(number: int) -> int:
    return len(str(abs(number)))


def count_words(text: str) -> dict[str, int]:
    cleaned = text.replace(",", "").replace(".", "").lower()
    counts: dict[str, int] = {}
    for word in cleaned.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def even_squares_from_list(numbers: Iterable[int]) -> list[int]:
    evens = filter(lambda x: x % 2 == 0, numbers)
    return list(map(lambda x: x ** 2, evens))


def analyze_students(students: dict[str, list[float]]) -> tuple[dict[str, float], str]:
    averages = {
        name: round(sum(grades) / len(grades), 2) if grades else 0.0
        for name, grades in students.items()
    }
    best_student = max(students, key=lambda name: max(students[name]) if students[name] else float("-inf"))
    return averages, best_student


def count_chars(text: str) -> dict[str, int]:
    return dict(Counter(text))


def filter_numbers_tuple(items: tuple[Any, ...]) -> tuple[int | float, ...]:
    return tuple(
        item for item in items
        if isinstance(item, (int, float)) and not isinstance(item, bool)
    )


def sort_strings_by_length(strings: list[str]) -> list[str]:
    return sorted(strings, key=len)


def sort_employees_by_salary(employees: dict[str, dict[str, Any]], descending: bool = False) -> list[dict[str, Any]]:
    return sorted(
        employees.values(),
        key=lambda emp: emp["salary"],
        reverse=descending,
    )


max_of_two = lambda a, b: a if a >= b else b


def unique_items_set(items: list[Any]) -> set[Any]:
    return set(items)


def sum_dict_values(data: dict[Any, int | float]) -> int | float:
    return sum(data.values())


def filter_gt10_even(numbers: list[int]) -> list[int]:
    return [num for num in numbers if num > 10 and num % 2 == 0]


def sum_tuple(numbers: tuple[int | float, ...]) -> int | float:
    return sum(numbers)


is_positive = lambda x: x > 0


def names_older_than(people: dict[str, int], age_threshold: int) -> list[str]:
    return [name for name, age in people.items() if age > age_threshold]


def tuple_min_max(numbers: tuple[int | float, ...]) -> tuple[int | float, int | float]:
    if not numbers:
        raise ValueError("Кортеж не може бути порожнім")
    return min(numbers), max(numbers)


def filter_divisible_by_3(numbers: list[int]) -> list[int]:
    return list(filter(lambda x: x % 3 == 0, numbers))


def string_to_indexed_pairs(text: str) -> list[tuple[str, int]]:
    return [(char, index) for index, char in enumerate(text)]


def divisible_by_3_or_5_generator(limit: int):
    for number in range(1, limit + 1):
        if number % 3 == 0 or number % 5 == 0:
            yield number


def call_limit(func: Callable[..., Any], max_calls: int) -> Callable[..., Any]:
    if max_calls < 0:
        raise ValueError("Ліміт викликів не може бути від'ємним")
    used_calls = 0

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal used_calls
        if used_calls >= max_calls:
            raise RuntimeError(f"Перевищено ліміт викликів ({max_calls})")
        used_calls += 1
        return func(*args, **kwargs)

    return wrapper


def create_membership_checker(numbers: list[int | float]) -> Callable[[int | float], bool]:
    allowed = set(numbers)

    def contains(value: int | float) -> bool:
        return value in allowed

    return contains


def create_template_formatter(template: str) -> Callable[..., str]:
    def format_value(*args: Any, **kwargs: Any) -> str:
        return template.format(*args, **kwargs)

    return format_value


def main() -> None:
    print("1.", count_digits(-987654))

    sample_text = "Привіт, світ! Привіт усім. Світ великий, світ цікавий."
    word_freq = count_words(sample_text)
    print("2.")
    for word, count in word_freq.items():
        print(f"{word}: {count}")

    nums_3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("3.", even_squares_from_list(nums_3))

    students_grades = {
        "Михайло": [10, 11, 12],
        "Микита": [8, 9, 10],
        "Тимофій": [11, 12, 12],
    }
    averages, best = analyze_students(students_grades)
    print("4.", averages, "| Найвища оцінка у:", best)

    print("5.", count_chars("abracadabra"))

    mixed_tuple = ("python", 42, True, 3.14, "test", 7, False)
    print("6.", filter_numbers_tuple(mixed_tuple))

    words_list = ["apple", "hi", "banana", "cat", "elephants"]
    print("7.", sort_strings_by_length(words_list))

    employees = {
        "e1": {"name": "Карина", "position": "Analyst", "salary": 2400},
        "e2": {"name": "Єгор", "position": "Backend Dev", "salary": 4100},
        "e3": {"name": "Іван", "position": "Designer", "salary": 2900},
    }
    print("8.", sort_employees_by_salary(employees))

    print("9.", max_of_two(19, 34))

    print("10.", unique_items_set([1, 2, 2, 3, 4, 4, 4, 5]))

    squares_map = {x: x ** 2 for x in range(1, 11)}
    print("11.", squares_map, "| Сума:", sum_dict_values(squares_map))

    print("12.", filter_gt10_even([4, 10, 12, 15, 18, 21, 24]))

    tuple_13 = (5, 10, 15, 20)
    print("13.", sum_tuple(tuple_13))

    print("14.", is_positive(5), is_positive(-2), is_positive(0))

    ages_map = {"Карина": 16, "Єгор": 25, "Іван": 19, "Ольга": 31}
    print("15.", names_older_than(ages_map, 20))

    print("16.", tuple_min_max((12, -7, 45, 0, 8)))

    print("17.", filter_divisible_by_3([1, 3, 4, 6, 9, 11, 12, 14, 15]))

    print("18.", string_to_indexed_pairs("Code"))

    print("19.", list(divisible_by_3_or_5_generator(20)))

    limited_add = call_limit(lambda a, b: a + b, 2)
    print("20.", limited_add(2, 3), limited_add(5, 7))
    try:
        limited_add(1, 1)
    except RuntimeError as exc:
        print("20 (очікувана помилка):", exc)

    in_list = create_membership_checker([10, 20, 30, 40])
    print("21.", in_list(20), in_list(99))

    greet = create_template_formatter("Вітаю, {}! Роль: {role}.")
    print("22.", greet("Микита", role="Student"))


if __name__ == "__main__":
    main()