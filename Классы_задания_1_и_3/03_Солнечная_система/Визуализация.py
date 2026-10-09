window_width = 900
window_height = 650
scale_factor = 1.0


def calculate_scale_factor(max_distance):
    global scale_factor
    scale_factor = 0.42 * min(window_width, window_height) / max(max_distance, 1.0)


def scale_x(x):
    return x * scale_factor + window_width / 2


def scale_y(y):
    return -y * scale_factor + window_height / 2


def create_body_image(space, body):
    x, y, r = scale_x(body.x), scale_y(body.y), body.R
    body.image = space.create_oval(x-r, y-r, x+r, y+r, fill=body.color, outline='')


def create_star_image(space, star):
    create_body_image(space, star)


def create_planet_image(space, planet):
    create_body_image(space, planet)


def update_object_position(space, body):
    x, y, r = scale_x(body.x), scale_y(body.y), body.R
    space.coords(body.image, x-r, y-r, x+r, y+r)


def update_system_name(space, name):
    space.delete('header')
    space.create_text(15, 15, anchor='nw', fill='white', text=name,
                      font=('Arial', 14), tags='header')
