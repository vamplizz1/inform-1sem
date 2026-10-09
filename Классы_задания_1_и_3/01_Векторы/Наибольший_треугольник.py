from Вектор import Vector, max_triangle_area


if __name__ == '__main__':
    n = int(input('Количество точек: '))
    points = [Vector(input()) for _ in range(n)]
    print(max_triangle_area(points))
