import os
import sys

def search_file(filename, current_dir=None):
    """Рекурсивный поиск файла"""
    if current_dir is None:
        current_dir = os.getcwd()

    original_dir = os.getcwd()

    try:
        os.chdir(current_dir)

        if filename in os.listdir('.'):
            filepath = os.path.join(current_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    lines = []
                    for i in range(5):
                        line = f.readline()
                        if not line:
                            break
                        lines.append(line.rstrip('\n'))
                    return lines
            except Exception as e:
                return [f"Ошибка при чтении файла: {e}"]

        for item in os.listdir('.'):
            if os.path.isdir(item) and not item.startswith('.'):
                result = search_file(filename, os.path.join(current_dir, item))
                if result:
                    return result

        return None

    finally:
        os.chdir(original_dir)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Использование: python file_search.py <имя_файла>")
    else:
        filename = sys.argv[1]
        result = search_file(filename)

        if result:
            print(f"Файл {filename} найден. Первые 5 строк:")
            for line in result:
                print(line)
        else:
            print(f"Файл {filename} не найден")