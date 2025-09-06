# Задание 2: Арифметические операции
# Реализуйте функции для выполнения основных арифметических операций


def add(a, b):
    """
    Сложение двух чисел
    """
    # Ваш код здесь
    return a+b
    pass


def subtract(a, b):
    """
    Вычитание b из a
    """
    # Ваш код здесь
    return a - b
    pass


def multiply(a, b):
    """
    Умножение двух чисел
    """
    # Ваш код здесь
    return a*b
    pass


def divide(a, b):
    """
    Деление a на b
    Должно вызывать исключение ZeroDivisionError при делении на ноль
    """
    # Ваш код здесь
    try:
        return a/b
    except ZeroDivisionError:
        raise ZeroDivisionError
    pass


def power(a, b):
    """
    Возведение числа a в степень b
    """
    # Ваш код здесь
    return a**b
    pass


def modulo(a, b):
    """
    Остаток от деления a на b
    """
    # Ваш код здесь
    return a%b
    pass


def floor_division(a, b):
    """
    Целочисленное деление a на b
    """
    # Ваш код здесь
    return a//b
    pass
