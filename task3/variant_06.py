# Лабораторная «Декораторы». Задание 3, вариант 6.
#
# Функция get_user() возвращает «запись из БД» — словарь.
# Напишите декоратор, который приводит все строковые значения в записи
# к верхнему регистру.
#
# Пример:
#   без декоратора get_user() -> {"id": 1, "name": "Иванов", "city": "СПб"}
#   с декоратором  get_user() -> {"id": 1, "name": "ИВАНОВ", "city": "СПБ"}

import functools

from sample_data import ONE_USER


def uppercase_strings(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: record = func(*args, **kwargs)
    # TODO: создать новый словарь, где все строковые значения в верхнем регистре
    # TODO: вернуть преобразованный словарь
    ...


@uppercase_strings
def get_user():
    return ONE_USER


if __name__ == "__main__":
    print(get_user())   # ожидается: {'id': 1, 'name': 'ИВАНОВ', 'age': 25, 'city': 'СПБ'}