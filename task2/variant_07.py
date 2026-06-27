# Лабораторная «Декораторы». Задание 2, вариант 7.
#
# Напишите ПАРАМЕТРИЗОВАННЫЙ декоратор @default(value), который
# возвращает value, если функция вернула None.
#
# Подсказка: параметризованный декоратор — это три уровня вложенности:
#   def default(value):       # принимает параметр
#       def decorator(func):  # принимает функцию
#           def wrapper(...):   # принимает аргументы вызова
#
# Пример: при @default("Нет данных") функция get_data() вернёт "Нет данных" вместо None.

import functools


def default(value):
    # TODO: реализовать все три уровня вложенности (decorator -> wrapper)
    # TODO: если результат None, вернуть value
    # TODO: иначе вернуть результат как есть
    # TODO: не забудьте functools.wraps на обёртке
    ...


@default("Нет данных")
def get_data():
    return None


if __name__ == "__main__":
    print(get_data())