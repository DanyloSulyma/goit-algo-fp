items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм: вибирає страви за найбільшим співвідношенням калорій до вартості.
    """
    # Рахуємо співвідношення калорій до вартості та сортуємо за спаданням
    sorted_items = sorted(
        items.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True
    )

    selected_items = []
    total_calories = 0
    total_cost = 0

    for item, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            selected_items.append(item)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return selected_items, total_calories


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування: знаходить оптимальний набір для
    максимізації калорій при заданому бюджеті.
    """
    item_names = list(items.keys())
    costs = [items[name]["cost"] for name in item_names]
    calories = [items[name]["calories"] for name in item_names]
    n = len(items)

    # Створюємо таблицю DP, де рядки - це страви, а стовпці - можливий бюджет від 0 до заданого
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнюємо таблицю
    for i in range(1, n + 1):
        for w in range(1, budget + 1):
            if costs[i - 1] <= w:
                # Вибираємо максимум між тим, щоб взяти поточну страву або не брати
                dp[i][w] = max(
                    calories[i - 1] + dp[i - 1][w - costs[i - 1]], dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Відновлюємо вибрані страви, проходячи таблицю у зворотному напрямку
    res = dp[n][budget]
    total_calories = res
    w = budget
    selected_items = []

    for i in range(n, 0, -1):
        if res <= 0:
            break
        # Якщо значення прийшло з попереднього рядка, страву не брали
        if res == dp[i - 1][w]:
            continue
        else:
            # Інакше страву було вибрано
            selected_items.append(item_names[i - 1])
            res = res - calories[i - 1]
            w = w - costs[i - 1]

    selected_items.reverse()
    return selected_items, total_calories


# --- Тестування алгоритмів ---
if __name__ == "__main__":
    budget = 100

    print(f"Бюджет: {budget}")
    print("-" * 40)

    greedy_items, greedy_calories = greedy_algorithm(items, budget)
    print("Жадібний алгоритм:")
    print(f"Вибрані страви: {greedy_items}")
    print(f"Сумарна калорійність: {greedy_calories}")

    print("-" * 40)

    dp_items, dp_calories = dynamic_programming(items, budget)
    print("Динамічне програмування:")
    print(f"Вибрані страви: {dp_items}")
    print(f"Сумарна калорійність: {dp_calories}")
