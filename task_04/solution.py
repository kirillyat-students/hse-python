# Задание 4: Условные операторы (if-else)
# Реализуйте функции с использованием условных операторов


def is_positive(number):
    """
    Возвращает True, если число положительное, иначе False
    """
    return True if number > 0 else False
    pass


def is_even(number):
    """
    Возвращает True, если число четное, иначе False
    """
    return True if number % 2 == 0 else False
    pass


def is_in_range(number, start, end):
    """
    Возвращает True, если число находится в диапазоне [start, end], иначе False
    """
    return True if start <= number <= end else False
    pass


def max_of_three(a, b, c):
    """
    Возвращает максимальное из трех чисел
    """
    lst = [a,b,c]
    return sorted(lst)[-1]
    pass


def fizz_buzz(number):
	if number % 3 == 0 and number % 5 == 0:
		return 'FizzBuzz'
	elif number % 5 == 0 and number % 3 != 0:
		return 'Buzz'
	elif number % 3 == 0 and number % 5 != 0:
		return 'Fizz'
	else:
		return str(number)
	pass


def grade_converter(score):
	if 90 <= score <= 100:
		return 'A'
	elif 80 <= score <= 89:
		return 'B'
	elif 70 <= score <= 79:
		return 'C'
	elif 60 <= score <= 69:
		return 'D'
	elif 0 <= score <= 59:
		return 'F'
	else:
		return 'Invalid score'
	pass
