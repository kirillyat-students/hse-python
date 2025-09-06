#Задание 3: Строки и операции со строками
# Реализуйте функции для работы со строками


def string_length(s):
    """
    Возвращает длину строки
    """
    return len(s)
    pass


def string_concatenation(s1, s2):
    """
    Соединяет две строки
    """
    return s1+s2
    pass


def string_to_uppercase(s):
    """
    Преобразует строку к верхнему регистру
    """
    return s.upper()
    pass


def string_to_lowercase(s):
    """
    Преобразует строку к нижнему регистру
    """
    return s.lower()
    pass


def string_replace(s, old, new):
    """
    Заменяет в строке s все вхождения подстроки old на new
    """
    s = s.replace(old, new)
    return s
    pass


def string_split(s, delimiter):
	lst = []
	if delimiter != '':
		s = s.split(delimiter)
		return s
	else:
		for i in range(len(s)):
			lst.append(s[i])
		return lst
	pass


def string_strip(s):
    """
    Удаляет начальные и конечные пробелы из строки
    """
    s = s.strip()
    return s
    pass


def is_palindrome(s):
    """
    Проверяет, является ли строка палиндромом
    (читается одинаково слева направо и справа налево)
"""
    s = ''.join(s.split())
    if s.lower() == s.lower()[::-1]: return True
    else: return False
