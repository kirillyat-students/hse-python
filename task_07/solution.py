# Задание 7: Списки и операции со списками
# Реализуйте функции для работы со списками


def create_list(start, end, step=1):
    """
    Создает список чисел от start до end (включительно) с шагом step
    """
    # Ваш код здесь
    return [i for i in range(start, end + 1, step)] if step > 0 else [i for i in range(start, end - 1, step)]


def find_element_index(lst, element):
    """
    Находит индекс первого вхождения элемента в список
    Если элемент не найден, возвращает -1
    """
    # Ваш код здесь
    for i in range(len(lst)):
        if lst[i] == element:
            return i
    return -1


def remove_duplicates(lst):
    """
    Удаляет дубликаты из списка, сохраняя порядок элементов
    """
    # Ваш код здесь
    taken = set()
    aa = []
    for i in lst:
        if i not in taken:
            aa.append(i)
            taken.add(i)
    return aa


def merge_lists(list1, list2):
    """
    Объединяет два списка в один, удаляя дубликаты
    """
    # Ваш код здесь
    aa = []
    taken = set()
    for i in list1:
        if i not in taken:
            aa.append(i)
            taken.add(i)
    for i in list2:
        if i not in taken:
            aa.append(i)
            taken.add(i)
    return aa


def list_intersection(list1, list2):
    """
    Возвращает список элементов, которые есть в обоих списках
    """
    aa = []
    for i in list1:
        if i in list2 and i not in aa:
            aa.append(i)
    return aa
    


def list_difference(list1, list2):
    """
    Возвращает список элементов, которые есть в list1, но отсутствуют в list2
    """
    # Ваш код здесь
    aa = []
    for i in list1:
        if i not in list2 and i not in aa:
            aa.append(i)
    return aa


def flatten_list(nested_list):
    """
    Преобразует вложенный список в плоский
    Например, [1, [2, 3], [4, [5, 6]]] -> [1, 2, 3, 4, 5, 6]
    """
    # Ваш код здесь
    aa = []
    for j in nested_list:
        if type(j) == list:
            j = flatten_list(j)
            for i in j:
                aa.append(i)
        else:
            aa.append(j)
    return aa
