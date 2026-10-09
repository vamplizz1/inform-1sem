import ast
import math
from itertools import combinations
from numbers import Real


class Vector:
    def __init__(self, x, y=None, z=None):
        if isinstance(x, str):
            assert y is None and z is None
            text = x.strip()
            assert text.startswith('{') and text.endswith('}')
            values = ast.literal_eval('(' + text[1:-1] + ')')
            assert isinstance(values, tuple) and len(values) == 3
            x, y, z = values
        assert all(isinstance(v, Real) and not isinstance(v, bool) for v in (x, y, z))
        self.x, self.y, self.z = x, y, z

    def __abs__(self):
        return math.hypot(self.x, self.y, self.z)

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, other):
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y + self.z * other.z
        if isinstance(other, Real) and not isinstance(other, bool):
            return Vector(self.x * other, self.y * other, self.z * other)
        return NotImplemented

    def __rmul__(self, other):
        return self * other

    def __str__(self):
        return f'{{{self.x}, {self.y}, {self.z}}}'


def center_of_mass(points):
    if not points:
        raise ValueError('Нужна хотя бы одна точка.')
    total = Vector(0, 0, 0)
    for point in points:
        total = total + point
    return total * (1 / len(points))


def max_triangle_area(points):
    if len(points) < 3:
        raise ValueError('Нужны хотя бы три точки.')
    maximum = 0.0
    for a, b, c in combinations(points, 3):
        u, v = b - a, c - a
        cross = Vector(u.y*v.z - u.z*v.y,
                       u.z*v.x - u.x*v.z,
                       u.x*v.y - u.y*v.x)
        maximum = max(maximum, abs(cross) / 2)
    return maximum


if __name__ == '__main__':
    a = Vector(input('Первый вектор {x, y, z}: '))
    b = Vector(input('Второй вектор {x, y, z}: '))
    k = float(input('Число для умножения: '))
    print('Модуль первого:', abs(a))
    print('Модуль второго:', abs(b))
    print('Сумма:', a + b)
    print('Разность:', a - b)
    print('Скалярное произведение:', a * b)
    print('Первый вектор, умноженный на число:', a * k)
