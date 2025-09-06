# Задание 5: Циклы (for)
# Реализуйте функции с использованием цикла for


def sum_of_numbers(n):
	sm = 0
	for i in range(1, n + 1):
		sm += i
	return sm
	pass


def factorial(n):
	pr = 1
	if n <= 1:
		return 1
	else:
		for i in range(1, n + 1):
			pr *= i
		return pr
	pass


def count_vowels(s):
   # """
   # Возвращает количество гласных букв в строке s
   # Гласные: 'a', 'e', 'i', 'o', 'u' (регистр не имеет значения)
   # """
	c = 0
	s = s.lower()
	for i in range(len(s)):
		if s[i] in 'aeiou':
			c += 1
	return c
	pass


def find_max(numbers):
   # """
   # Возвращает максимальное число из списка numbers
   # Если список пуст, возвращает None
   # """
	if numbers == []:
		return None
	else:
		return max(numbers)
	pass


def filter_even_numbers(numbers):
    #"""
    #Возвращает новый список, содержащий только четные числа из списка numbers
    #"""
	lst = []
	for i in range(len(numbers)):
		if abs(numbers[i]) % 2 == 0:
			lst.append(numbers[i])
	return lst
	pass


def generate_multiplication_table(n):
    #"""
    #Возвращает таблицу умножения размером n x n в виде списка списков
    #Например, для n=3 результат должен быть:
    #[
    #    [1, 2, 3],
    #    [2, 4, 6],
    #    [3, 6, 9]
    #]
    #"""
	table = []
	if n == 1:
		return [[1]]
	else:
		for i in range(1, n + 1):
			row = []
			for j in range(1, n + 1):
				row.append(i * j)
			table.append(row)
		return table	
	pass
