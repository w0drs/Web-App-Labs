def fact_rec(n):
    """Рекурсивное вычисление факториала"""
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)


def fact_it(n):
    """Итеративное вычисление факториала"""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == '__main__':
    import time

    n = 10

    start = time.time()
    result_rec = fact_rec(n)
    time_rec = time.time() - start

    start = time.time()
    result_it = fact_it(n)
    time_it = time.time() - start

    print(f"Факториал {n} рекурсивно: {result_rec}")
    print(f"Факториал {n} итеративно: {result_it}")
    print(f"Время рекурсивного вычисления: {time_rec:.6f} сек")
    print(f"Время итеративного вычисления: {time_it:.6f} сек")

# Факториал 10 рекурсивно: 3628800
# Факториал 10 итеративно: 3628800
# Время рекурсивного вычисления: 0.000003 сек
# Время итеративного вычисления: 0.000003 сек
