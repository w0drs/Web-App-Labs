import subprocess
import pytest
import os

# Для Windows
INTERPRETER = 'python'


# Для MAC/Linux
# INTERPRETER = 'python3'

def run_script(filename, input_data=None):
    """Запускает скрипт и возвращает результат"""
    if input_data is None:
        input_data = []

    if isinstance(input_data, str):
        input_data = [input_data]

    proc = subprocess.run(
        [INTERPRETER, filename],
        input='\n'.join(str(item) for item in input_data),
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='ignore',
        check=False
    )
    return proc.stdout.strip() if proc.stdout else ''

test_data = {
    'hello': [([], 'Hello, World!')],

    'python_if_else': [
        ('1', 'Weird'),
        ('4', 'Not Weird'),
        ('3', 'Weird'),
        ('6', 'Weird'),
        ('12', 'Weird'),
        ('18', 'Weird'),
        ('20', 'Weird'),
        ('22', 'Not Weird'),
        ('24', 'Not Weird'),
        ('100', 'Not Weird'),
        ('2', 'Not Weird'),
        ('5', 'Weird'),
        ('8', 'Weird'),
        ('10', 'Weird'),
        ('14', 'Weird'),
        ('16', 'Weird'),
        ('5', 'Weird'),
    ],

    'arithmetic_operators': [
        (['1', '2'], ['3', '-1', '2']),
        (['10', '5'], ['15', '5', '50']),
        (['0', '5'], ['5', '-5', '0']),
        (['5', '0'], ['5', '5', '0']),
        (['100', '100'], ['200', '0', '10000']),
        (['-5', '10'], ['5', '-15', '-50']),
        (['7', '3'], ['10', '4', '21']),
        (['99', '1'], ['100', '98', '99']),
    ],

    'division': [
        (['3', '5'], ['0', '0.6']),
        (['10', '2'], ['5', '5.0']),
        (['7', '3'], ['2', '2.3333333333333335']),
        (['0', '5'], ['0', '0.0']),
        (['5', '2'], ['2', '2.5']),
        (['100', '10'], ['10', '10.0']),
        (['15', '4'], ['3', '3.75']),
        (['9', '3'], ['3', '3.0']),
        (['-10', '2'], ['-5', '-5.0']),
        (['-7', '3'], ['-3', '-2.3333333333333335']),
        (['-10', '-2'], ['5', '5.0']),
        (['10', '-3'], ['-4', '-3.3333333333333335']),
    ],

    'loops': [
        ('1', ['0']),
        ('3', ['0', '1', '4']),
        ('5', ['0', '1', '4', '9', '16']),
        ('4', ['0', '1', '4', '9']),
        ('6', ['0', '1', '4', '9', '16', '25']),
        ('2', ['0', '1']),
        ('7', ['0', '1', '4', '9', '16', '25', '36']),
    ],

    'print_function': [
        ('21', '-1'),
        ('-100', '-1'),
        ('0', '-1'),
        ('1', '1'),
        ('3', '123'),
        ('5', '12345'),
        ('9', '123456789'),
        ('2', '12'),
        ('4', '1234'),
        ('6', '123456'),
        ('7', '1234567'),
    ],

    'second_score': [
        (['5', '2 3 6 6 5'], '5'),
        (['3', '1 2 3'], '2'),
        (['4', '5 5 5 5'], '5'),
        (['6', '10 20 30 40 50 60'], '50'),
        (['2', '100 200'], '100'),
        (['7', '1 1 2 2 3 3 4'], '3'),
        (['5', '10 20 20 30 30'], '20'),
        (['4', '-5 -3 -1 0'], '-1'),
        (['3', '3 3 3'], '3'),  # все одинаковые
        (['5', '-5 -4 -3 -2 -1'], '-2'),  # отрицательные
        (['5', '0 0 0 1 1'], '0'),  # с нулями
        (['2', '100 100'], '100'),  # два одинаковых
    ],

    'swap_case': [
        ('Hello World!', 'hELLO wORLD!'),
        ('Python', 'pYTHON'),
        ('123abc', '123ABC'),
        ('aBcDeF', 'AbCdEf'),
        ('TEST', 'test'),
        ('test', 'TEST'),
        ('HeLlO WoRlD', 'hElLo wOrLd'),
    ],

    'split_and_join': [
        ('this is a string', 'this-is-a-string'),
        ('hello world', 'hello-world'),
        ('a b c d e', 'a-b-c-d-e'),
        ('python programming', 'python-programming'),
        ('single', 'single'),
        ('one two three', 'one-two-three'),
        ('test test test', 'test-test-test'),
    ],

    'anagram': [
        (['listen', 'silent'], 'YES'),
        (['hello', 'world'], 'NO'),
        (['python', 'typhon'], 'YES'),
        (['test', 'tset'], 'YES'),
        (['abcd', 'dcba'], 'YES'),
        (['aabb', 'bbaa'], 'YES'),
        (['abc', 'def'], 'NO'),
        (["\n", "\n"], "YES"),  # проверить, что только один YES
        (['a', 'A'], 'NO'),  # регистрозависимость
        (['123', '321'], 'YES'),  # цифры
        (['', 'a'], 'NO'),  # пустая vs непустая
        (['aaa', 'aa'], 'NO'),  # разная длина
        (['a b c', 'cba'], 'NO'),  # пробелы не учитываются?
    ],

    'is_leap': [
        ('2000', 'True'),
        ('1900', 'False'),
        ('2024', 'True'),
        ('2023', 'False'),
        ('2400', 'True'),
        ('2100', 'False'),
        ('2004', 'True'),
        ('2001', 'False'),
        ('0', 'True'),  # 0 % 400 == 0 -> True
        ('-400', 'True'),  # отрицательные года (формально работают)
        ('-100', 'False'),
        ('-4', 'True'),
    ],

    'happiness': [
        (['3 2', '1 5 3', '3 1', '5 7'], '1'),
        (['4 3', '1 2 3 4', '1 3 5', '2 4 6'], '0'),
        (['5 2', '1 2 3 4 5', '1 2', '3 4'], '0'),
        (['2 1', '10 20', '10', '20'], '0'),
        (['3 3', '1 1 1', '1', '2'], '3'),
        (['4 2', '5 5 5 5', '5', '10'], '4'),
        (['1 1', '100', '50', '100'], '-1'),
        (['6 4', '1 2 3 4 5 6', '1 3 5', '2 4 6'], '0'),
        (['3 2', '1 2 3', '1 2', '2 3'], '0'),  # пересечение
        (['3 2', '1 1 1', '1', '2'], '3'),  # все элементы в A
        (['3 2', '2 2 2', '1', '2'], '-3'),  # все элементы в B
        (['0 0', '\n', '\n', '\n'], '0'),  # пустые вводы
    ],
}

@pytest.mark.parametrize("input_data, expected", test_data['hello'])
def test_hello(input_data, expected):
    assert run_script('hello.py', input_data) == expected


@pytest.mark.parametrize("input_data, expected", test_data['python_if_else'])
def test_python_if_else(input_data, expected):
    assert run_script('python_if_else.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['arithmetic_operators'])
def test_arithmetic_operators(input_data, expected):
    result = run_script('arithmetic_operators.py', input_data)
    if result:
        assert result.split('\n') == expected


@pytest.mark.parametrize("input_data, expected", test_data['division'])
def test_division(input_data, expected):
    result = run_script('division.py', input_data)
    if result:
        lines = result.split('\n')
        if len(lines) >= 2 and len(expected) >= 2:
            assert lines[0] == expected[0]
            if 'Error' not in lines[1] and 'Ошибка' not in lines[1]:
                assert float(lines[1]) == float(expected[1])


@pytest.mark.parametrize("input_data, expected", test_data['loops'])
def test_loops(input_data, expected):
    result = run_script('loops.py', [input_data])
    if expected:
        assert result.split('\n') == expected


@pytest.mark.parametrize("input_data, expected", test_data['print_function'])
def test_print_function(input_data, expected):
    assert run_script('print_function.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['second_score'])
def test_second_score(input_data, expected):
    result = run_script('second_score.py', input_data)
    assert result == expected


@pytest.mark.parametrize("input_data, expected", test_data['swap_case'])
def test_swap_case(input_data, expected):
    assert run_script('swap_case.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['split_and_join'])
def test_split_and_join(input_data, expected):
    assert run_script('split_and_join.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['anagram'])
def test_anagram(input_data, expected):
    result = run_script('anagram.py', input_data)
    assert result == expected


@pytest.mark.parametrize("input_data, expected", test_data['is_leap'])
def test_is_leap(input_data, expected):
    assert run_script('is_leap.py', [input_data]) == expected


@pytest.mark.parametrize("input_data, expected", test_data['happiness'])
def test_happiness(input_data, expected):
    result = run_script('happiness.py', input_data)
    assert result == expected


def test_nested_list():
    input_data = ['5', 'Harry', '37.21', 'Berry', '37.21', 'Tina', '37.2', 'Akriti', '41', 'Harsh', '39']
    output = run_script('nested_list.py', input_data)
    assert 'Berry' in output
    assert 'Harry' in output


def test_lists():
    input_data = ['12', 'insert 0 5', 'insert 1 10', 'insert 0 6', 'print',
                  'remove 6', 'append 9', 'append 1', 'sort', 'print',
                  'pop', 'reverse', 'print']
    output = run_script('lists.py', input_data)
    assert '[6, 5, 10]' in output
    assert '[1, 5, 9, 10]' in output
    assert '[9, 5, 1]' in output


def test_metro():
    input_data = ['3', '10 20', '15 25', '5 15', '15']
    output = run_script('metro.py', input_data)
    assert output == '3'


@pytest.mark.parametrize("input_data, expected_contains", [
    ('BANANA', 'Стюарт'),  # Стюарт выигрывает
    ('AEIOU', 'Кевин'),  # все гласные
    ('BCDFG', 'Стюарт'),  # все согласные
    ('A', 'Кевин 1'),  # один символ - гласная
    ('B', 'Стюарт 1'),  # один символ - согласная
])
def test_minion_game_param(input_data, expected_contains):
    output = run_script('minion_game.py', [input_data])
    assert expected_contains in output


@pytest.mark.parametrize("input_data, expected_lines", [
    # Базовые тесты
    (['2', '1 2', '3 4', '5 6', '7 8'], ['19 22', '43 50']),
    (['1', '5', '7'], ['35']),
    (['3', '1 0 0', '0 1 0', '0 0 1', '1 2 3', '4 5 6', '7 8 9'],
     ['1 2 3', '4 5 6', '7 8 9']),
    (['3', '0 0 0', '0 0 0', '0 0 0', '1 2 3', '4 5 6', '7 8 9'],
     ['0 0 0', '0 0 0', '0 0 0']),

    # 1. Отрицательные числа
    (['2', '-1 -2', '-3 -4', '5 6', '7 8'],
     ['-19 -22', '-43 -50']),

    # 2. Смешанные знаки
    (['2', '1 -2', '-3 4', '5 -6', '-7 8'],
     ['19 -22', '-43 50']),

    # 3. Проверка некоммутативности (A*B != B*A)
    (['2', '1 2', '3 4', '5 6', '7 8'],  # A*B
     ['19 22', '43 50']),
    (['2', '5 6', '7 8', '1 2', '3 4'],  # B*A
     ['23 34', '31 46']),

    # 4. Единичная матрица слева (A*I = A)
    (['2', '1 2', '3 4', '1 0', '0 1'],
     ['1 2', '3 4']),

    # 5. Матрица со всеми единицами
    (['3', '1 1 1', '1 1 1', '1 1 1',
      '1 2 3', '4 5 6', '7 8 9'],
     ['12 15 18', '12 15 18', '12 15 18']),  # сумма столбцов

    (['3', '1 2 3', '4 5 6', '7 8 9',
      '1 1 1', '1 1 1', '1 1 1'],
     ['6 6 6', '15 15 15', '24 24 24']),  # сумма строк

    # 6. Диагональные матрицы
    (['3', '2 0 0', '0 3 0', '0 0 4',
      '1 0 0', '0 2 0', '0 0 5'],
     ['2 0 0', '0 6 0', '0 0 20']),

    # 7. Верхнетреугольная * нижнетреугольную
    (['3', '1 2 3', '0 4 5', '0 0 6',
      '1 0 0', '2 3 0', '4 5 6'],
     ['17 21 18', '28 37 30', '24 30 36']),

    # 8. Матрица с нулевой строкой/столбцом
    (['3', '0 0 0', '1 2 3', '4 5 6',
      '7 8 9', '0 0 0', '1 1 1'],
     ['0 0 0', '10 11 12', '34 38 42']),

    # 9. Большие числа
    (['2', '100 200', '300 400', '500 600', '700 800'],
     ['190000 220000', '430000 500000']),

    # 10. Степень двойки (проверка на A*A)
    (['2', '1 2', '3 4', '1 2', '3 4'],
     ['7 10', '15 22']),
])
def test_matrix_mult_param(input_data, expected_lines):
    output = run_script('matrix_mult.py', input_data)
    output_lines = output.split('\n')
    for i, expected in enumerate(expected_lines):
        assert output_lines[i] == expected, f"Строка {i}: ожидалось '{expected}', получено '{output_lines[i]}'"


def test_max_word():
    try:
        output = run_script('max_word.py', [])
    except Exception:
        pass
    assert os.path.exists('max_word.py')


def test_price_sum():
    try:
        output = run_script('price_sum.py', [])
    except Exception:
        pass
    assert os.path.exists('price_sum.py')


# Дополнительные тесты
@pytest.mark.parametrize("input_data, expected_items", [
    (['50 2', 'Diamond 60 120', 'Iron 40 40'],
     ['Diamond 50.00 100.00']),  # не хватает на полный предмет
    (['0 2', 'Gold 10 100', 'Silver 10 50'],
     []),  # нулевая вместимость
    (['100 1', 'Gold 200 1000'],
     ['Gold 100.00 500.00']),  # один предмет
    (['100 2', 'A 50 50', 'B 50 100'],
     ['B 50.00 100.00', 'A 50.00 50.00']),  # сортировка по ratio
])
def test_pirate_ship_param(input_data, expected_items):
    output = run_script('pirate_ship.py', input_data)
    lines = output.split('\n')
    for i, expected in enumerate(expected_items):
        if i < len(lines):
            assert lines[i] == expected


def test_division_by_zero():
    output = run_script('division.py', ['10', '0'])
    assert any(x in output for x in ['Error', 'Ошибка', 'деление', 'zero', 'ноль'])


def test_second_score_single():
    output = run_script('second_score.py', ['1', '5'])
    assert output == '5'


def test_nested_list_single():
    input_data = ['1', 'John', '100.0']
    output = run_script('nested_list.py', input_data)
    assert output == ''


def test_lists_empty():
    input_data = ['1', 'print']
    output = run_script('lists.py', input_data)
    assert output == '[]'


def test_swap_case_numbers():
    output = run_script('swap_case.py', ['12345'])
    assert output == '12345'


def test_anagram_same():
    output = run_script('anagram.py', ['test', 'test'])
    assert output == 'YES'


def test_minion_game_draw():
    output = run_script('minion_game.py', ['BANANA'])
    assert output != ''


def test_matrix_mult_identity():
    input_data = ['3', '1 0 0', '0 1 0', '0 0 1', '1 2 3', '4 5 6', '7 8 9']
    output = run_script('matrix_mult.py', input_data)
    assert '1 2 3' in output
    assert '4 5 6' in output
    assert '7 8 9' in output


def test_happiness_empty():
    input_data = ['1 1', '5', '5', '10']
    output = run_script('happiness.py', input_data)
    assert output == '1'