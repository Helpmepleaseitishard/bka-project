import math
# Добавление функций для выполнения программы
def get_hypotenuse(a, b):
    return math.sqrt(math.pow(a, 2) + math.pow(b, 2))
def get_area(a, b):
    return a * b
# Выполнение программы с помощью функций
if __name__ == "__main__":
    print("введите a:")
    a = int(input())
    print("введите b:")
    b = int(input())
    print("c =", get_hypotenuse(a, b))