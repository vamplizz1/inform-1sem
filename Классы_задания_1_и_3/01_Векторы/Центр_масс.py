from Вектор import Vector, center_of_mass


if __name__ == '__main__':
    n = int(input('Количество точек одинаковой массы: '))
    points = [Vector(input()) for _ in range(n)]
    print(center_of_mass(points))
