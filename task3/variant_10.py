# Лабораторная «Декораторы». Задание 3, вариант 10.
#
# Функция get_users() возвращает список «записей из БД».
# Напишите декоратор, который возвращает список значений поля "name"
# по всем записям.
#
# Пример:
#   без декоратора get_users() -> [{"name": "Иванов", ...}, {"name": "Петров", ...}, ...]
#   с декоратором  get_users() -> ["Иванов", "Петров", ...]

import functools

from sample_data import USERS


def get_names_list(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: records = func(*args, **kwargs)
    # TODO: извлечь список имён из всех записей
    # TODO: вернуть список имён
    ...


@get_names_list
def get_users():
    return USERS


if __name__ == "__main__":
    names = get_users()
    print(f"Список имён: {', '.join(names)}")