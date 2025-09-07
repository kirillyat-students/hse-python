# Задание 12: Чтение из файла
# Реализуйте функции для чтения данных из файлов


def read_file_content(file_path):
    """
    Читает и возвращает содержимое текстового файла
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.read()
    f.close()
    return a

def count_lines(file_path):
    """
    Возвращает количество строк в файле
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.readlines()
    f.close()
    return len(a)


def count_words(file_path):
    """
    Возвращает количество слов в файле
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.read()
    w = a.split()
    f.close()
    return len(w)

def find_word(file_path, word):
    """
    Проверяет, содержится ли слово в файле
    Возвращает True, если слово найдено, иначе False
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.read()
    f.close()
    if word in a:
        return True
    return False

def get_line_by_number(file_path, line_number):
    """
    Возвращает строку из файла по ее номеру (нумерация с 1)
    Если номер строки больше количества строк, возвращает None
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.readlines()
    f.close()
    for i in range(len(a)):
        if i + 1 == line_number:
            return a[i].strip()
        


def get_longest_line(file_path):
    """
    Возвращает самую длинную строку из файла
    """
    # Ваш код здесь
    f = open(file_path)
    a = f.readlines()
    f.close()
    return sorted(a, key=len)[-1].strip()
    


def get_most_common_word(file_path):
    """
    Возвращает самое часто встречающееся слово в файле
    и количество его вхождений в формате (слово, количество)
    """
    # Ваш код здесь
    aa = {}
    f = open(file_path)
    a = f.readlines()
    for l in a:
        s = ''
        for j in l:
            if j.isalpha() or j == ' ':
                s += j
        s = s.split()
        for w in s:
            if w in aa:
                aa[w] += 1
            else:
                aa[w] = 1
    maxx = max(aa.values())
    for k, v in aa.items():
        if v == maxx:
            return (k, v)





