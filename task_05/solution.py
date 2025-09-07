# Задание 5: Циклы (for)
# Реализуйте функции с использованием цикла for


def sum_of_numbers(n):
    """
    Возвращает сумму чисел от 1 до n включительно
    """
    # Ваш код здесь
    return sum(range(1, n + 1))


def factorial(n):
    """
    Возвращает факториал числа n (произведение чисел от 1 до n)
    Для n <= 1 возвращает 1
    """
    # Ваш код здесь
    ans = 1
    for i in range(2, n + 1):
        ans *= i
    return ans


def count_vowels(s):
    """
    Возвращает количество гласных букв в строке s
    Гласные: 'a', 'e', 'i', 'o', 'u' (регистр не имеет значения)
    """
    # Ваш код здесь
    s = s.lower()
    c = 0
    for i in s:
        if i in 'aeiou':
            c += 1
    return c


def find_max(numbers):
    """
    Возвращает максимальное число из списка numbers
    Если список пуст, возвращает None
    """
    # Ваш код здесь
    if numbers:
        return max(numbers)
    else:
        return None


def filter_even_numbers(numbers):
    """
    Возвращает новый список, содержащий только четные числа из списка numbers
    """
    # Ваш код здесь
    news = []
    for i in numbers:
        if i % 2 == 0:
            news.append(i)
    return news


def generate_multiplication_table(n):
    """
    Возвращает таблицу умножения размером n x n в виде списка списков
    Например, для n=3 результат должен быть:
    [
        [1, 2, 3],
        [2, 4, 6],
        [3, 6, 9]
    ]
    """
    # Ваш код здесь
    a = []
    for i in range(1, n + 1):
        line = []
        for j in range(1, n + 1):
            line.append(i * j)
        a.append(line)
    return a
