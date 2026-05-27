from timeit import timeit

from boyer_moore_search import boyer_moore_search
from kmp_search import kmp_search
from rabin_karp_search import rabin_karp_search

with open("text_1.txt", "r", encoding="cp1251") as f:
    text_1 = f.read()
with open("text_2.txt", "r", encoding="utf-8") as f:
    text_2 = f.read()


FUNCTIONS = [kmp_search, boyer_moore_search, rabin_karp_search]
FUNCTION_NAMES = {
    "kmp_search": "Кнута-Морріса-Пратта",
    "boyer_moore_search": "Боєра-Мура",
    "rabin_karp_search": "Рабіна-Карпа",
}
PATTERNS = {
    "t1-start": "За всю історію комп'ютерних наук",
    "t1-middle": "цей алгоритм від двійкового пошуку",
    "t1-end": "де код - це всього лише інструмент",
    "t2-start": "необхідність порівняльного аналізу та вибору оптимального методу",
    "t2-middle": "це структура даних, у якій пошук елементу здійснюється на основі його ключа",
    "t2-end": "саме сховище даних має високі показники",
    "non-existent": "з Новим 2026 роком!",
}


def measure_ms(func, text, pattern, number):
    total_s = timeit(lambda: func(text, pattern), number=number)
    avg_ms = (total_s / number) * 1000.0
    return (func.__name__, avg_ms)


def test_algorithms(text, pattern, repeats):
    return sorted(
        [measure_ms(func, text, pattern, number=repeats) for func in FUNCTIONS],
        key=lambda t: t[1],
    )


def determine_winner(case, repeats):
    (
        title,
        text,
        pattern,
    ) = case
    res_arr = test_algorithms(text, pattern, repeats)
    print("\n", title)
    for name, ms in res_arr:
        print(f"    {FUNCTION_NAMES[name]:<25} : {ms:10.3f} ms")
    winner = res_arr[0]
    print(f"    -> Переможець: {FUNCTION_NAMES[winner[0]]} ({winner[1]:.3f} ms)")


def main():
    repeats = 100
    cases = [
        ("Текст №1: існуюча підстрока на початку", text_1, PATTERNS["t1-start"]),
        ("Текст №1: існуюча підстрока в середині", text_1, PATTERNS["t1-middle"]),
        ("Текст №1: існуюча підстрока наприкінці", text_1, PATTERNS["t1-end"]),
        ("Текст №1: НЕіснуюча підстрока", text_1, PATTERNS["non-existent"]),
        ("Текст №2: існуюча підстрока на початку", text_2, PATTERNS["t2-start"]),
        ("Текст №2: існуюча підстрока в середині", text_2, PATTERNS["t2-middle"]),
        ("Текст №2: існуюча підстрока наприкінці", text_2, PATTERNS["t2-end"]),
        ("Текст №2: НЕіснуюча підстрока", text_2, PATTERNS["non-existent"]),
    ]
    print("Початок перевірки функцій пошуку.")
    print("=" * 50)
    print(f"\nТестування за допомогою модуля timeit, кількість повторів - {repeats}")
    for case in cases:
        determine_winner(case, repeats)

    print("=" * 50)
    print("Завершення перевірки функцій пошуку.")


if __name__ == "__main__":
    main()
