items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм вибору страв:
    максимізує співвідношення калорій до вартості (calories / cost),
    не перевищуючи заданий бюджет
    Повертає:
        selected - список обраних страв (назви),
        total_cost - загальна вартість обраних страв,
        total_calories - загальні калорії обраних страв
    """

    # Формуємо список (назва, cost, calories, ratio)
    items_with_ratio = []
    for name, info in items.items():
        cost = info["cost"]
        calories = info["calories"]
        ratio = calories / cost
        items_with_ratio.append((name, cost, calories, ratio))

    # Сортуємо за ratio (калорії/ціна) за спаданням
    items_with_ratio.sort(key=lambda x: x[3], reverse=True)

    selected = []
    total_cost = 0
    total_calories = 0

    # Жадібно додаємо страви, поки вистачає бюджету
    for name, cost, calories, ratio in items_with_ratio:
        if total_cost + cost <= budget:
            selected.append(name)
            total_cost += cost
            total_calories += calories

    return selected, total_cost, total_calories


# використання
if __name__ == "__main__":
    budget = 100
    chosen, cost_sum, cal_sum = greedy_algorithm(items, budget)

    print(f"Бюджет: {budget}")
    print("Обрані страви:", chosen)
    print("Загальна вартість:", cost_sum)
    print("Загальні калорії:", cal_sum)


items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


# Динамічне програмування


def dynamic_programming(items, budget):
    """
    Динамічне програмування:
    максимізує суму калорій при обмеженні по бюджету.

    Повертає:
        selected - список назв обраних страв
        total_cost - сумарна вартість
        total_calories - сумарні калорії (максимум)
    """

    # Перетворюємо словник у список для зручності індексації
    names = list(items.keys())
    n = len(names)

    costs = [items[name]["cost"] for name in names]
    calories = [items[name]["calories"] for name in names]

    # dp[i][b] = максимум калорій, які можна набрати,
    #            використовуючи перші i страв при бюджеті b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Заповнення таблиці DP
    for i in range(1, n + 1):
        cost_i = costs[i - 1]
        cal_i = calories[i - 1]
        for b in range(budget + 1):
            # Не беремо страву i
            dp[i][b] = dp[i - 1][b]
            # Якщо можемо взяти цю страву — перевіряємо, чи стане краще
            if cost_i <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost_i] + cal_i)

    # Оптимальна кількість калорій
    total_calories = dp[n][budget]

    # Відновлення набору страв
    selected = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            # Страву i-1 використано
            selected.append(names[i - 1])
            b -= costs[i - 1]

    selected.reverse()  # щоб порядок був "природніший"

    total_cost = sum(items[name]["cost"] for name in selected)

    return selected, total_cost, total_calories


# Приклад використання
if __name__ == "__main__":
    budget = 100
    chosen, cost_sum, cal_sum = dynamic_programming(items, budget)

    print(f"Бюджет: {budget}")
    print("Оптимальний набір страв:", chosen)
    print("Загальна вартість:", cost_sum)
    print("Загальні калорії:", cal_sum)
