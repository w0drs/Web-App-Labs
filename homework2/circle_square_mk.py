import random
import math


def circle_square_mk(r, n):
    """Вычисление площади окружности методом Монте-Карло"""
    count = 0
    for _ in range(n):
        x = random.uniform(-r, r)
        y = random.uniform(-r, r)
        if x ** 2 + y ** 2 <= r ** 2:
            count += 1

    square_area = (2 * r) ** 2
    return (count / n) * square_area


if __name__ == '__main__':
    r = 1.0
    exact = math.pi * r ** 2

    for n in [100, 1000, 10000, 100000]:
        estimated = circle_square_mk(r, n)
        error = abs(estimated - exact)
        print(f"n={n}: {estimated:.6f}, ошибка={error:.6f}")

    # n=100: 3.160000, ошибка=0.018407
    # n=1000: 3.228000, ошибка=0.086407
    # n=10000: 3.128800, ошибка=0.012793
    # n=100000: 3.137280, ошибка=0.004313