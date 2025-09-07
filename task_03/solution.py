# Задание 3: Строки и операции со строками
# Реализуйте функции для работы со строками


def string_length(s):
    """
    Возвращает длину строки
    """
    # Ваш код здесь
    cc = 0
    for i in s:
        cc += 1
    return cc


def string_concatenation(s1, s2):
    """
    Соединяет две строки
    """
    # Ваш код здесь
    return s1 + s2


def string_to_uppercase(s):
    """
    Преобразует строку к верхнему регистру
    """
    # Ваш код здесь
    st = ''
    for i in s:
        st += i.upper()
    return st


def string_to_lowercase(s):
    """
    Преобразует строку к нижнему регистру
    """
    # Ваш код здесь
    return s.lower()


def string_replace(s, old, new):
    """
    Заменяет в строке s все вхождения подстроки old на new
    """
    # Ваш код здесь
    return s.replace(old, new)


def string_split(s, delimiter):
    """
    Разбивает строку по указанному разделителю
    """
    # Ваш код здесь
    if not delimiter:
        return list(s)
    return s.split(delimiter)


def string_strip(s):
    """
    Удаляет начальные и конечные пробелы из строки
    """
    # Ваш код здесь
    return s.strip()


def is_palindrome(s):
    """
    Проверяет, является ли строка палиндромом
    (читается одинаково слева направо и справа налево)
    Регистр и пробелы не учитываются
    """
    # Ваш код здесь
    s = ''.join([i for i in s.lower() if s.isalnum()])
    return True if s == s[::-1] else False
