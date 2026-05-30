def wrapper(f):
    def fun(l):
        formatted = []
        for phone in l:
            digits = ''.join(filter(str.isdigit, phone))

            if len(digits) == 10:
                digits = '7' + digits
            elif digits.startswith('8'):
                digits = '7' + digits[1:]
            elif digits.startswith('0'):
                digits = '7' + digits[1:]

            if len(digits) == 11 and digits.startswith('7'):
                formatted.append(f"+7 ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:]}")

        return f(formatted)

    return fun


@wrapper
def sort_phone(l):
    return sorted(l)


if __name__ == '__main__':
    l = [input() for _ in range(int(input()))]
    print(*sort_phone(l), sep='\n')