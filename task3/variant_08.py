# Лабораторная «Декораторы». Задание 3, вариант 8.
#
# Функция get_users() возвращает список «записей из БД».
# Напишите декоратор, который из списка возвращает запись с максимальным age.
#
# Пример:
#   без декоратора get_users() -> [{"age": 25, ...}, {"age": 34, ...}, {"age": 19, ...}]
#   с декоратором  get_users() -> {"age": 34, ...}

import functools

from sample_data import USERS


def get_oldest(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: records = func(*args, **kwargs)
    # TODO: найти и вернуть запись с максимальным age
    # TODO: используйте max() с параметром key
    ...


@get_oldest
def get_users():
    return USERS


if __name__ == "__main__":
    oldest = get_users()
    print(f"Самый старший: {oldest['name']}, {oldest['age']} лет")