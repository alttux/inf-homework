# Начальное множество с исходным числом
current_numbers = {4}

# Выполняем ровно 5 шагов
for _ in range(5):
    next_numbers = set()
    for num in current_numbers:
        # Применяем первую команду: прибавить 2
        next_numbers.add(num + 2)
        # Применяем вторую команду: вычесть 1
        next_numbers.add(num - 1)
    # Обновляем текущее множество
    current_numbers = next_numbers

# Выводим результат
print(f"Полученные числа: {sorted(current_numbers)}")
print(f"Количество различных чисел: {len(current_numbers)}")