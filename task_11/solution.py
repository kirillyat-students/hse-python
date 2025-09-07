# Задание 11: Кортежи
# Реализуйте функции для работы с кортежами


def create_point(x, y):
    """
    Создает кортеж, представляющий точку в двумерном пространстве
    """
    # Ваш код здесь
    return (x, y)


def get_coordinates(point):
    """
    Возвращает координаты x и y из кортежа-точки
    """
    # Ваш код здесь
    return point[0], point[1]


def calculate_distance(point1, point2):
    """
    Вычисляет евклидово расстояние между двумя точками
    """
    # Ваш код здесь
    return ((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2) ** 0.5


def create_rectangle(top_left, bottom_right):
    """
    Создает кортеж, представляющий прямоугольник
    по координатам верхнего левого и нижнего правого углов
    """
    # Ваш код здесь
    return (top_left, bottom_right)


def calculate_area(rectangle):
    """
    Вычисляет площадь прямоугольника
    """
    # Ваш код здесь
    return abs(rectangle[0][0] - rectangle[1][0]) * abs(rectangle[0][1] - rectangle[1][1])


def is_point_inside(rectangle, point):
    """
    Проверяет, находится ли точка внутри прямоугольника
    """
    # Ваш код здесь
    x, y = point
    if rectangle[0][0] <= x <= rectangle[1][0] and rectangle[1][1] <= y <= rectangle[0][1]:
        return True
    return False


def swap_coordinates(point):
    """
    Меняет местами координаты x и y в точке
    """
    # Ваш код здесь
    return  (point[1], point[0])
