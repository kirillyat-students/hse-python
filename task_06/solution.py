# Задание 6: Циклы (while)
# Реализуйте функции с использованием цикла while


def sum_of_digits(number):
    """
    Возвращает сумму цифр числа
    Например, для 123 результат должен быть 1 + 2 + 3 = 6
    """
    # Ваш код здесь
    ans = 0
    while number > 0:
        ans += number % 10
        number //= 10
    return ans  


def count_digits(number):
    """
    Возвращает количество цифр в числе
    Например, для 123 результат должен быть 3
    """
    # Ваш код здесь
    ans = 0
    if number == 0:
        return 1
    while number > 0:
        ans += 1
        number //= 10
    return ans


def reverse_number(number):
    """
    Возвращает число, записанное в обратном порядке
    Например, для 123 результат должен быть 321
    """
    # Ваш код здесь
    rev_num = 0
    while number > 0:
        dig = number % 10 
        rev_num = rev_num * 10 + dig
        number //= 10
    return rev_num


def is_prime(number):
    """
    Проверяет, является ли число простым
    Простое число - это число больше 1, которое делится только на 1 и на само себя
    """
    # Ваш код здесь
    i = 2
    if number <= 1:
        return False
    if number == 2:
        return True
    while i < int(number ** 0.5) + 1:
        if number % i == 0:
            return False
        i += 1
    return True


def gcd(a, b):
    """
    Находит наибольший общий делитель (НОД) двух чисел
    Используйте алгоритм Евклида
    """
    a, b = max(a, b), min(a, b)
    # Ваш код здесь
    while a != 0 and b != 0:
        a, b = b, a % b
    return a


def binary_search(sorted_list, target):
    """
    Реализует бинарный поиск элемента в отсортированном списке
    Возвращает индекс элемента, если он найден, иначе -1
    """
    # Ваш код здесь
    l = 0
    r = len(sorted_list)
    if not sorted_list or not target in sorted_list:
        return -1
    while r - l  > 1:
        m = (r + l) // 2
        if sorted_list[m] > target:
            r = m
        else:
            l = m
    return l
    
    

