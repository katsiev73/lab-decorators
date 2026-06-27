# Лабораторная «Декораторы». Задание 3, вариант 7.
#
# Функция get_user() возвращает «запись из БД» — словарь.
# Напишите декоратор, который удаляет из записи поле "id".
#
# Пример:
#   без декоратора get_user() -> {"id": 1, "name": "Иванов", "age": 25, "city": "СПб"}
#   с декоратором  get_user() -> {"name": "Иванов", "age": 25, "city": "СПб"}

import functools

from sample_data import ONE_USER


def remove_id(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: record = func(*args, **kwargs)
    # TODO: создать новый словарь без поля "id"
    # TODO: вернуть словарь без id
    ...


@remove_id
def get_user():
    return ONE_USER


if __name__ == "__main__":
    print(get_user())   # ожидается: {'name': 'Иванов', 'age': 25, 'city': 'СПб'}