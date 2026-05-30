def process_list(arr):
    result = []
    for i in arr:
        if i % 2 == 0:
            result.append(i ** 2)
        else:
            result.append(i ** 3)
    return result


def process_list_lc(arr):
    """С использованием list comprehension"""
    return [i ** 2 if i % 2 == 0 else i ** 3 for i in arr]


def process_list_gen(arr):
    """Генератор"""
    for i in arr:
        yield i ** 2 if i % 2 == 0 else i ** 3


if __name__ == '__main__':
    import time

    arr = list(range(1000))

    start = time.time()
    process_list(arr)
    time1 = time.time() - start

    start = time.time()
    process_list_lc(arr)
    time2 = time.time() - start

    start = time.time()
    list(process_list_gen(arr))
    time3 = time.time() - start

    print(f"Обычная функция: {time1:.6f} сек")
    print(f"List comprehension: {time2:.6f} сек")
    print(f"Генератор: {time3:.6f} сек")
    # Обычная функция: 0.000126 сек
    # List comprehension: 0.000115 сек
    # Генератор: 0.000134 сек