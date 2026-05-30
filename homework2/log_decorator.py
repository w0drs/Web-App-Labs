import datetime


def function_logger(log_file):
    def decorator(func):
        def wrapper(*args, **kwargs):
            start_time = datetime.datetime.now()

            try:
                result = func(*args, **kwargs)
                has_result = True
            except Exception as e:
                end_time = datetime.datetime.now()
                duration = end_time - start_time

                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(f"{func.__name__}\n")
                    f.write(f"{start_time}\n")
                    f.write(f"args: {args}, kwargs: {kwargs}\n")
                    f.write(f"result: Ошибка: {e}\n")
                    f.write(f"{end_time}\n")
                    f.write(f"{duration}\n")
                    f.write("-" * 40 + "\n")

                raise

            end_time = datetime.datetime.now()
            duration = end_time - start_time

            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"{func.__name__}\n")
                f.write(f"{start_time}\n")
                f.write(f"args: {args}, kwargs: {kwargs}\n")
                f.write(f"result: {result}\n")
                f.write(f"{end_time}\n")
                f.write(f"{duration}\n")
                f.write("-" * 40 + "\n")

            return result

        return wrapper

    return decorator


@function_logger('test.log')
def test_func(a, b):
    return a + b


if __name__ == '__main__':
    test_func(1, 2)
    test_func(3, 4)