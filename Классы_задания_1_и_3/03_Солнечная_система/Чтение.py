import math
from Физика import Star, Planet


def parse_parameters(line, body):
    tokens = line.split()
    if len(tokens) != 8 or tokens[0].lower() != body.type:
        raise ValueError('Неверная строка с параметрами тела.')
    body.R = int(tokens[1])
    body.color = tokens[2]
    body.m, body.x, body.y, body.Vx, body.Vy = map(float, tokens[3:])
    if body.R <= 0 or body.m <= 0:
        raise ValueError('Радиус и масса должны быть положительными.')
    if not all(math.isfinite(v) for v in (body.m, body.x, body.y, body.Vx, body.Vy)):
        raise ValueError('Параметры должны быть конечными числами.')


def parse_star_parameters(line, star):
    parse_parameters(line, star)


def parse_planet_parameters(line, planet):
    parse_parameters(line, planet)


def read_space_objects_data_from_file(filename):
    objects = []
    with open(filename, encoding='utf-8-sig') as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            kind = line.split()[0].lower()
            if kind == 'star':
                body = Star()
            elif kind == 'planet':
                body = Planet()
            else:
                raise ValueError('Неизвестный тип тела: ' + kind)
            parse_parameters(line, body)
            objects.append(body)
    if not objects:
        raise ValueError('В файле нет тел.')
    if len({(body.x, body.y) for body in objects}) != len(objects):
        raise ValueError('Координаты тел не должны совпадать.')
    return objects


def write_space_objects_data_to_file(filename, objects):
    with open(filename, 'w', encoding='utf-8') as file:
        for body in objects:
            print(body.type.capitalize(), body.R, body.color, body.m,
                  body.x, body.y, body.Vx, body.Vy, file=file)
