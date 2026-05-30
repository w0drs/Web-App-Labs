def sum_and_sub(a, b):
    return a + b, a - b

if __name__ == '__main__':
    result = sum_and_sub(10, 5)
    print(f"Сумма: {result[0]}, Разность: {result[1]}")