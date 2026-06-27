# Лабораторная «Декораторы». Задание 3, вариант 3.
#
# Функция get_users() возвращает список «записей из БД».
# Напишите декоратор, который из списка записей оставляет только те,
# где age > 18.
#
# Пример:
#   без декоратора get_users() -> [{"id": 1, "age": 25, ...}, {"id": 2, "age": 17, ...}, ...]
#   с декоратором  get_users() -> [{"id": 1, "age": 25, ...}, ...]  # только взрослые

import functools

from sample_data import USERS


def filter_adults(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: records = func(*args, **kwargs)
    # TODO: вернуть отфильтрованный список, где age > 18
    ...


@filter_adults
def get_users():
    return USERS


if __name__ == "__main__":
    result = get_users()
    print(f"Найдено {len(result)} взрослых пользователей")
    for user in result:
        print(f"  {user['name']}: {user['age']} лет")