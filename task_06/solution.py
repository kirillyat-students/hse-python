# Задание 6: Циклы (while)
# Реализуйте функции с использованием цикла while


def sum_of_digits(number):
    #"""
    #Возвращает сумму цифр числа
    #Например, для 123 результат должен быть 1 + 2 + 3 = 6
    #"""
	return sum(list(map(int, str(number))))
	pass


def count_digits(number):
    #"""
    #Возвращает количество цифр в числе
    #Например, для 123 результат должен быть 3
    #"""
	return len(str(number))
	pass


def reverse_number(number):
    #"""
    #Возвращает число, записанное в обратном порядке
    #Например, для 123 результат должен быть 321
    #"""
	return int(str(number)[::-1])
	pass


def is_prime(number):
    #"""
    #Проверяет, является ли число простым
    #Простое число - это число больше 1, которое делится только на 1 и на само себя
    #"""
	if number > 1:
		for i in range(2, int(number ** 0.5) + 1):
			if number % i == 0:
				return False
				break
		return True
	else: return False
	pass


def gcd(a, b):
    #"""
    #Находит наибольший общий делитель (НОД) двух чисел
    #Используйте алгоритм Евклида
    #"""
	while a != 0 and b != 0:
		if a > b:
			a = a - b
		else:
			b = b - a
	return max(a,b)
	pass


def binary_search(sorted_list, target):
    #"""
    #Реализует бинарный поиск элемента в отсортированном списке
    #Возвращает индекс элемента, если он найден, иначе -1
    #"""
	l = 0
	r = len(sorted_list) - 1
	if target not in sorted_list:
		return -1
	else:
		while l <= r:
			mid = (l+r) // 2
			if sorted_list[mid] == target:
				return mid
			if sorted_list[mid] < target:
				l = mid + 1
			else:
				r = mid - 1
	pass
