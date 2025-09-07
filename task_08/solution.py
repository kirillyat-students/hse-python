# Задание 8: Функции
# Реализуйте различные функции согласно их описанию


def greet(name):
    """
    Возвращает приветствие для имени
    Например, "Привет, Иван!"
    """
    # Ваш код здесь
    return f'Привет, {name}!'


def absolute_value(number):
    """
    Возвращает абсолютное значение числа
    """
    # Ваш код здесь
    return number if number > 0 else -number


def calculate_area(shape, *args):
    """
    Вычисляет площадь фигуры

    Параметры:
    - shape: строка, тип фигуры ("circle", "rectangle", "triangle")
    - *args: аргументы для вычисления площади
        - для "circle": радиус
        - для "rectangle": длина и ширина
        - для "triangle": основание и высота

    Возвращает:
    - площадь фигуры или None, если тип фигуры неизвестен
    """
    # Ваш код здесь
    if shape == 'circle':
        return 3.141592653589793 * args[0] ** 2
    if shape == 'rectangle':
        return args[0] * args[1]
    if shape == 'triangle':
        return args[0] * args[1] / 2


def apply_operation(operation, a, b):
    """
    Применяет операцию к двум числам

    Параметры:
    - operation: строка, операция ("add", "subtract", "multiply", "divide")
    - a, b: числа

    Возвращает:
    - результат операции или None, если операция неизвестна
    """
    # Ваш код здесь
    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        if b != 0:
            return a / b
        return None
    else:
        return None

def create_multiplier(factor):
    """
    Создает и возвращает функцию, которая умножает свой аргумент на factor

    Пример использования:
    double = create_multiplier(2)
    result = double(5)  # result = 10
    """
    # Ваш код здесь
    return lambda x: x * factor


def apply_to_each(func, items):
    """
    Применяет функцию func к каждому элементу списка items
    и возвращает список результатов

    Пример использования:
    result = apply_to_each(lambda x: x*2, [1, 2, 3])  # result = [2, 4, 6]
    """
    # Ваш код здесь
    return [func(i) for i in items]
