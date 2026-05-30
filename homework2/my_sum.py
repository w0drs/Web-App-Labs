def my_sum(*args):
    """Сумма произвольного количества аргументов"""
    return sum(args)

if __name__ == '__main__':
    print(my_sum(1, 2, 3))
    print(my_sum(1, 2, 3, 4, 5))
    print(my_sum())