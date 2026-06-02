import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(num_rolls):
    """
    Симулює кидки двох кубиків і повертає словник з відсотковою ймовірністю кожної суми.
    """
    # Ініціалізуємо словник для підрахунку кількості випадінь кожної суми (від 2 до 12)
    sums_count = {i: 0 for i in range(2, 13)}

    # Виконуємо симуляцію задану кількість разів
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        roll_sum = die1 + die2
        sums_count[roll_sum] += 1

    # Обчислюємо ймовірності у відсотках
    probabilities = {k: (v / num_rolls) * 100 for k, v in sums_count.items()}
    return probabilities


def main():
    # Кількість ітерацій (чим більше, тим точніший результат методу Монте-Карло)
    num_rolls = 1_000_000
    mc_probabilities = simulate_dice_rolls(num_rolls)

    # Аналітичні дані для порівняння (з умови завдання)
    analytical_probs = {
        2: 2.78,
        3: 5.56,
        4: 8.33,
        5: 11.11,
        6: 13.89,
        7: 16.67,
        8: 13.89,
        9: 11.11,
        10: 8.33,
        11: 5.56,
        12: 2.78,
    }

    # 1. Вивід таблиці в консоль
    print(f"Кількість симуляцій: {num_rolls}\n")
    print(f"{'Сума':<8} | {'Монте-Карло (%)':<18} | {'Аналітична (%)':<18}")
    print("-" * 50)
    for sum_val in range(2, 13):
        mc_val = mc_probabilities[sum_val]
        an_val = analytical_probs[sum_val]
        print(f"{sum_val:<8} | {mc_val:<18.2f} | {an_val:<18.2f}")

    # 2. Побудова графіка
    sums = list(mc_probabilities.keys())
    mc_vals = list(mc_probabilities.values())
    analytic_vals = list(analytical_probs.values())

    plt.figure(figsize=(12, 6))

    # Стовпчики для методу Монте-Карло
    plt.bar(
        sums, mc_vals, alpha=0.7, label="Монте-Карло", color="dodgerblue", width=0.4
    )

    # Зміщуємо стовпчики аналітичних розрахунків для зручного порівняння
    plt.bar(
        [x + 0.4 for x in sums],
        analytic_vals,
        alpha=0.7,
        label="Аналітичні розрахунки",
        color="tomato",
        width=0.4,
    )

    # Налаштування візуала
    plt.title("Порівняння ймовірностей сум при киданні двох кубиків", fontsize=14)
    plt.xlabel("Сума на двох кубиках", fontsize=12)
    plt.ylabel("Ймовірність (%)", fontsize=12)
    plt.xticks([x + 0.2 for x in sums], sums)
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.7)

    # Відображення графіка
    plt.show()


if __name__ == "__main__":
    main()
