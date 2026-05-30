import os
import sys


def sort_files_by_extension(directory):
    """Сортировка файлов по расширению"""
    if not os.path.isdir(directory):
        print(f"Ошибка: {directory} не является директорией")
        return

    files = [f for f in os.listdir(directory)
             if os.path.isfile(os.path.join(directory, f))]

    if not files:
        print("В директории нет файлов")
        return

    files_by_ext = {}
    for file in files:
        name, ext = os.path.splitext(file)
        ext = ext.lower()
        if ext not in files_by_ext:
            files_by_ext[ext] = []
        files_by_ext[ext].append(file)

    sorted_exts = sorted(files_by_ext.keys())

    for ext in sorted_exts:
        sorted_files = sorted(files_by_ext[ext])
        for file in sorted_files:
            print(file)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Использование: python files_sort.py <директория>")
    else:
        sort_files_by_extension(sys.argv[1])