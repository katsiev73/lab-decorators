# Лабораторная «Декораторы». Задание 3, вариант 9.
#
# Функция get_user() возвращает «запись из БД» — словарь.
# Напишите декоратор, который добавляет в запись поле "is_adult"
# со значением True, если age >= 18, иначе False.
#
# Пример:
#   без декоратора get_user() -> {"id": 1, "name": "Иванов", "age": 25, ...}
#   с декоратором  get_user() -> {"id": 1, "name": "Иванов", "age": 25, ..., "is_adult": True}

import functools

from sample_data import ONE_USER


def add_is_adult(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: record = func(*args, **kwargs)
    # TODO: добавить поле "is_adult" в зависимости от age
    # TODO: вернуть обновлённый словарь
    ...


@add_is_adult
def get_user():
    return ONE_USER


if __name__ == "__main__":
    user = get_user()
    print(f"{user['name']}: is_adult={user['is_adult']}")