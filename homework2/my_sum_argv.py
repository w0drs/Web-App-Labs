import sys

def my_sum(*args):
    """Сумма произвольного количества аргументов"""
    return sum(args)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        try:
            numbers = [float(arg) for arg in sys.argv[1:]]
            result = my_sum(*numbers)
            print(int(result) if result.is_integer() else result)
        except ValueError:
            print("Ошибка: все аргументы должны быть числами")
    else:
        print("0")