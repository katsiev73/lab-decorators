# Лабораторная «Декораторы». Задание 3, вариант 2.
#
# Функция get_user() возвращает «запись из БД» — словарь.
# Напишите декоратор, который преобразует результат функции так, чтобы
# возвращались ТОЛЬКО поля "id" и "name" (новый словарь).
#
# Пример:
#   без декоратора get_user() -> {"id": 1, "name": "Иванов", "age": 25, "city": "СПб"}
#   с декоратором  get_user() -> {"id": 1, "name": "Иванов"}

import functools

from sample_data import ONE_USER


def extract_id_name(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: record = func(*args, **kwargs)
    # TODO: вернуть новый словарь только с полями "id" и "name"
    ...


@extract_id_name
def get_user():
    return ONE_USER


if __name__ == "__main__":
    print(get_user())   # ожидается: {'id': 1, 'name': 'Иванов'}