# Лабораторная «Декораторы». Задание 3, вариант 5.
#
# Функция get_users() возвращает список «записей из БД».
# Напишите декоратор, который сортирует список записей по полю "name".
#
# Пример:
#   без декоратора get_users() -> [{"name": "Петров", ...}, {"name": "Иванов", ...}, ...]
#   с декоратором  get_users() -> [{"name": "Иванов", ...}, {"name": "Петров", ...}, ...]

import functools

from sample_data import USERS


def sort_by_name(func):
    # TODO: создать функцию-обёртку (с functools.wraps)
    # TODO: внутри получить результат функции: records = func(*args, **kwargs)
    # TODO: вернуть отсортированный по полю "name" список
    # TODO: используйте sorted() с параметром key
    ...


@sort_by_name
def get_users():
    return USERS


if __name__ == "__main__":
    result = get_users()
    print("Пользователи по алфавиту:")
    for user in result:
        print(f"  {user['name']}")