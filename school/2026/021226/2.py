def count_programs(start, target, forbidden):
    # Создаем массив для хранения количества путей
    # dp[i] будет хранить число программ, приводящих к числу i
    dp = [0] * (target + 1)

    # До стартового числа можно добраться 1 способом (пустая программа)
    dp[start] = 1

    for i in range(start, target + 1):
        # Если текущее число запрещено, обнуляем пути и пропускаем его
        if i == forbidden:
            dp[i] = 0
            continue

        # Если до числа i можно добраться хотя бы одной программой
        if dp[i] > 0:
            # Команда 1: Прибавить 2
            if i + 2 <= target:
                dp[i + 2] += dp[i]

            # Команда 2: Прибавить 3
            if i + 3 <= target:
                dp[i + 3] += dp[i]

            # Команда 3: Умножить на 2
            if i * 2 <= target:
                dp[i * 2] += dp[i]

    return dp[target]


# Параметры задачи
start_num = 2
target_num = 24
forbidden_num = 12

# Запуск
result = count_programs(start_num, target_num, forbidden_num)
print(f"Количество подходящих программ: {result}")