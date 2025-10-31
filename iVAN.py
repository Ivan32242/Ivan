def get_integer(prompt, min_value=1, max_value=20):
    while True:
        s = input(prompt).strip()
        if '.' in s or ',' in s:
            print("Помилка: введено дробове число. Введіть ціле число.")
            continue
        if not s.isdigit():
            print("Помилка: введіть додатне ціле число без знаків і букв.")
            continue
        n = int(s)
        if n < min_value or n > max_value:
            print(f"Помилка: число має бути від {min_value} до {max_value}.")
            continue
        return n


def get_sort_method():
    print("\nОберіть метод сортування:")
    print("1 — за алфавітом (Від А до Я)")
    print("2 — за алфавітом у зворотному порядку (Від Я до А)")
    print("3 — за довжиною назви (Спочатку коротші)")
    while True:
        choice = input("Введіть 1, 2 або 3: ").strip()
        if choice in ("1", "2", "3"):
            return int(choice)
        print("Невірний вибір. Спробуйте ще раз.")


def main():
    print("=== Програма: Сортування розділів документа ===")
    count = get_integer("Введіть кількість розділів (1..20): ", 1, 20)
    method = get_sort_method()
    sections = []
    print("\nВведіть назви розділів:")
    while len(sections) < count:
        title = input(f"Назва розділу #{len(sections) + 1}: ").strip()
        if title == "":
            print("Назва не може бути порожньою. Спробуйте ще раз.")
            continue
        if title in sections:
            print("Ця назва вже введена — дублікати не додаються.")
            continue
        sections.append(title)
    if method == 1:
        sections.sort(key=lambda s: s.lower())
    elif method == 2:
        sections.sort(key=lambda s: s.lower(), reverse=True)
    else:
        sections.sort(key=lambda s: (len(s), s.lower()))
    print("\n=== Відсортований список розділів ===")
    for i, section in enumerate(sections, start=1):
        print(f"{i}. {section}")


if __name__ == "__main__":
    main()