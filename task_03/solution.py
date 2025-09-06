# Задание 3: Строки и операции со строками
# Реализуйте функции для работы со строками


def string_length(s):
    """
    Возвращает длину строки
    """
    # Ваш код здесь
    return len(s)
    pass


def string_concatenation(s1, s2):
    """
    Соединяет две строки
    """
    # Ваш код здесь
    return s1+s2
    pass


def string_to_uppercase(s):
    """
    Преобразует строку к верхнему регистру
    """
    # Ваш код здесь
    return s.upper()
    pass


def string_to_lowercase(s):
    """
    Преобразует строку к нижнему регистру
    """
    # Ваш код здесь
    return s.lower()
    pass


def string_replace(s, old, new):
    """
    Заменяет в строке s все вхождения подстроки old на new
    """
    # Ваш код здесь
    return s.replace(old, new)
    pass


def string_split(s, delimiter):
    """
    Разбивает строку по указанному разделителю
    """
    # Ваш код здесь
    return s.split(delimiter)
    pass


def string_strip(s):
    """
    Удаляет начальные и конечные пробелы из строки
    """
    # Ваш код здесь
    return s.strip()
    pass


def is_palindrome(s):
    """
    Проверяет, является ли строка палиндромом
    (читается одинаково слева направо и справа налево)
    Регистр и пробелы не учитываются
    """
    # Ваш код здесь
    cleaned_string = s.lower().replace(" ", "")
    return cleaned_string == cleaned_string[::-1]

    pass
