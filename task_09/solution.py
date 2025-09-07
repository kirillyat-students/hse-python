# Задание 9: Словари
# Реализуйте функции для работы со словарями


def create_person(name, age, city):
    """
    Создает и возвращает словарь, представляющий человека
    с ключами 'name', 'age', 'city'
    """
    # Ваш код здесь
    return {'name': name, 'age': age, 'city':city}


def get_value(dictionary, key, default=None):
    """
    Возвращает значение из словаря по ключу
    Если ключ отсутствует, возвращает default
    """
    # Ваш код здесь
    return dictionary[key] if key in dictionary else default


def update_dict(dictionary, key, value):
    """
    Обновляет словарь, добавляя или изменяя пару ключ-значение
    Возвращает обновленный словарь
    """
    # Ваш код здесь
    dictionary[key] = value
    return dictionary


def merge_dicts(dict1, dict2):
    """
    Объединяет два словаря в один новый
    Если ключи повторяются, значения из dict2 имеют приоритет
    """
    # Ваш код здесь
    ala = {}
    for k, v in dict1.items():
        ala[k] = v
    for k, v in dict2.items():
        ala[k] = v
    return ala

def invert_dict(dictionary):
    """
    Создает новый словарь, где ключи и значения поменяны местами
    Предполагается, что значения в исходном словаре уникальны
    """
    # Ваш код здесь
    a = {}
    for k, v in dictionary.items():
        a[v] = k
    return a


def count_words(text):
    """
    Подсчитывает количество вхождений каждого слова в тексте
    Возвращает словарь, где ключи - слова, значения - количество вхождений
    Слова приводятся к нижнему регистру и очищаются от знаков препинания
    """
    # Ваш код здесь
    txt = ''
    for i in text:
        if i.isalpha() or i == ' ':
            txt += i.lower()
    a = {}
    for i in txt.split():
        if i in a:
            a[i] += 1
        else:
            a[i] = 1
    return a


def filter_by_value(dictionary, condition):
    """
    Фильтрует словарь по значению, используя функцию condition
    Возвращает новый словарь с парами, для которых condition(value) == True

    Пример использования:
    filter_by_value({'a': 1, 'b': 2, 'c': 3}, lambda x: x > 1)
    Вернет: {'b': 2, 'c': 3}
    """
    # Ваш код здесь
    aa = {}
    for k, v in dictionary.items():
        if condition(v):
            aa[k] = v
    return aa


