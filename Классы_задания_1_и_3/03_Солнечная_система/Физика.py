import math

gravitational_constant = 6.67408e-11


class Body:
    def __init__(self, m=1, x=0, y=0, Vx=0, Vy=0, R=5, color='white'):
        self.m = m
        self.x, self.y = x, y
        self.Vx, self.Vy = Vx, Vy
        self.Fx = self.Fy = 0.0
        self.R, self.color = R, color
        self.image = None


class Star(Body):
    type = 'star'

    def __init__(self, **kwargs):
        kwargs.setdefault('color', 'yellow')
        super().__init__(**kwargs)


class Planet(Body):
    type = 'planet'

    def __init__(self, **kwargs):
        kwargs.setdefault('color', 'green')
        super().__init__(**kwargs)


def calculate_force(body, space_objects):
    body.Fx = body.Fy = 0.0
    for obj in space_objects:
        if body is obj:
            continue
        dx, dy = obj.x - body.x, obj.y - body.y
        distance = math.hypot(dx, dy)
        if distance == 0:
            raise ValueError('Координаты двух тел совпали.')
        factor = gravitational_constant * body.m * obj.m / distance**3
        body.Fx += factor * dx
        body.Fy += factor * dy


def move_space_object(body, dt):
    ax, ay = body.Fx / body.m, body.Fy / body.m
    body.x += body.Vx * dt + ax * dt**2 / 2
    body.y += body.Vy * dt + ay * dt**2 / 2
    body.Vx += ax * dt
    body.Vy += ay * dt


def recalculate_space_objects_positions(space_objects, dt):
    if not math.isfinite(dt) or dt <= 0:
        raise ValueError('Шаг времени должен быть положительным.')
    if any(body.m <= 0 for body in space_objects):
        raise ValueError('Массы должны быть положительными.')
    for body in space_objects:
        calculate_force(body, space_objects)
    old_accelerations = [(body.Fx / body.m, body.Fy / body.m) for body in space_objects]
    for body in space_objects:
        move_space_object(body, dt)
    for body in space_objects:
        calculate_force(body, space_objects)
    for body, (ax, ay) in zip(space_objects, old_accelerations):
        body.Vx += (body.Fx / body.m - ax) * dt / 2
        body.Vy += (body.Fy / body.m - ay) * dt / 2


def calculate_angular_velocity(body, center):
    x, y = body.x-center.x, body.y-center.y
    vx, vy = body.Vx-center.Vx, body.Vy-center.Vy
    r2 = x*x + y*y
    if r2 == 0:
        raise ValueError('Расстояние до центрального тела равно нулю.')
    return (x*vy-y*vx) / r2


def calculate_areal_velocity(body, center):
    x, y = body.x-center.x, body.y-center.y
    vx, vy = body.Vx-center.Vx, body.Vy-center.Vy
    return (x*vy-y*vx) / 2
