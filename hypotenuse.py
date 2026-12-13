import math

def get_hypotenuse(a, b):
    return math.sqrt(math.pow(a, 2) + math.pow(b, 2))

if __name__ == "__main__":
    print("Введите a:")
    a = int(input())
    print("Введите b:")
    b = int(input())
    print("c =", get_hypotenuse(a, b))