import random
from collections import Counter
import matplotlib.pyplot as plt


# Теоретичні ймовірності (аналітичні дані)

combinations_per_sum = {
    2: 1/36,
    3: 2/36,
    4: 3/36,
    5: 4/36,
    6: 5/36,
    7: 6/36,
    8: 5/36,
    9: 4/36,
    10: 3/36,
    11: 2/36,
    12: 1/36
}


# Симуляція кидків кубиків(Монте-Карло)


def simulate_dice_rolls(n_rolls=100_000):
    counts = Counter()

    for _ in range(n_rolls):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        s = d1 + d2
        counts[s] += 1

    return counts


def monte_carlo_probabilities(counts, n_rolls):
    return {s: counts[s] / n_rolls for s in range(2, 13)}


# Таблиця порівняння


def print_comparison_table(empirical):
    print(f"{'Сума':^6} | {'Емпірична (MC)':^22} | {'Теоретична':^18} | {'Різниця':^10}")
    print("-" * 70)

    for s in range(2, 13):
        p_emp = empirical[s]
        p_theor = combinations_per_sum[s]
        diff = abs(p_emp - p_theor)

        print(f"{s:^6} | {p_emp*100:7.2f}% ({p_emp:.4f}) | "
              f"{p_theor*100:7.2f}% ({p_theor:.4f}) | {diff:.4f}")


# Графік порівняння


def plot_probabilities(empirical):
    sums = list(range(2, 13))
    emp_values = [empirical[s] for s in sums]
    theor_values = [combinations_per_sum[s] for s in sums]

    plt.figure(figsize=(8, 5))

    plt.bar([s - 0.15 for s in sums], emp_values, width=0.3, label="Емпірична (Монте-Карло)")
    plt.bar([s + 0.15 for s in sums], theor_values, width=0.3, label="Теоретична")

    plt.xticks(sums)
    plt.xlabel("Сума на двох кубиках")
    plt.ylabel("Ймовірність")
    plt.title("Ймовірності сум при киданні двох кубиків")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

# Головна функція


def main():
    n_rolls = 100_000

    counts = simulate_dice_rolls(n_rolls)
    empirical = monte_carlo_probabilities(counts, n_rolls)

    print(f"\nКількість кидків: {n_rolls}\n")
    print_comparison_table(empirical)

    plot_probabilities(empirical)


if __name__ == "__main__":
    main()


# Теоретична ймовірність —
# це ймовірність, яку ми обчислюємо математично,
# без проведення експериментів.
#
# Наприклад, при киданні двох кубиків є 36 можливих комбінацій (6 × 6).
# Кількість комбінацій, що дають суму 7 — дорівнює 6.
#
# Тому теоретична ймовірність:
# P(сума = 7) = 6 / 36 = 0.1667 = 16.67%
#
# Це значення вважається точним,
# якщо кубики чесні та ймовірності рівномірні.


# Емпірична (експериментальна) ймовірність —
# це ймовірність, отримана на основі експериментів або симуляцій.
#
# Наприклад, якщо ми кидаємо два кубики 1000 разів
# і сума 7 випала 168 разів, тоді:
#
# P(сума = 7) ≈ 168 / 1000 = 0.168 = 16.8%
#
# Це приблизна оцінка,
# і вона залежить від кількості спостережень.


# Основна різниця:
#
# • Теоретична ймовірність — обчислюється математично → є точною.
# • Емпірична ймовірність — базується на експерименті → є наближеною.


# Важливий закон:
#
# Чим більше експериментів ми проводимо,
# тим ближче емпірична ймовірність наближається до теоретичної.
#
# Це називається "закон великих чисел".
