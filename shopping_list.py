def get_items():
    """Считывает покупки построчно до пустой строки."""
    items = []
    print("Вводите покупки по одной (нажмите Enter на пустой строке для завершения):")
    while True:
        item = input().strip()
        if item == "":
            break
        items.append(item)
    return items


def analyze_items(items):
    """Находит уникальные товары и повторы без учёта регистра."""
    unique_items = []
    duplicates = []
    seen = set()
    seen_duplicates = set()

    for item in items:
        lower_item = item.lower()
        if lower_item not in seen:
            seen.add(lower_item)
            unique_items.append(item)
        elif lower_item not in seen_duplicates:
            seen_duplicates.add(lower_item)
            duplicates.append(item)

    return unique_items, duplicates


def print_report(items, unique_items, duplicates):
    """Выводит итоговый результат на экран."""
    if not items:
        print("Список покупок пуст.")
        return

    print(f"\nВсего позиций: {len(items)}")
    print("Список без повторов:", ", ".join(unique_items))

    if duplicates:
        print("Повторяющиеся позиции:", ", ".join(duplicates))
    else:
        print("Повторов нет.")


def main():
    items = get_items()
    unique_items, duplicates = analyze_items(items)
    print_report(items, unique_items, duplicates)


if __name__ == "__main__":
    main()