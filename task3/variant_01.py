# Лабораторная «Декораторы». Задание 3, вариант 1.
#
# Функция get_user() возвращает «запись из БД» — словарь.
# Напишите декоратор, который преобразует результат функции так, чтобы
# возвращалось ТОЛЬКО значение поля "name".
#
# Пример:
#   без декоратора get_user() -> {"id": 1, "name": "Иванов", ...}
#   с декоратором  get_user() -> "Иванов"

import functools

from sample_data import ONE_USER


def extract_name(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: record = func(*args, **kwargs)
    # TODO: вернуть значение поля "name" из record
    ...


@extract_name
def get_user():
    return ONE_USER


if __name__ == "__main__":
    print(get_user())   # ожидается: Иванов
