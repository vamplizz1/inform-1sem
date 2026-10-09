import math
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import Физика as physics
import Чтение as files
import Визуализация as visuals


class SolarApp:
    def __init__(self, root):
        self.root = root
        root.title('Солнечная система')
        self.objects = []
        self.running = False
        self.after_id = None
        self.time = 0.0
        self.initial_areas = {}
        self.max_errors = {}
        self.center = None
        self.canvas = tk.Canvas(root, width=visuals.window_width,
                                height=visuals.window_height, bg='#080d19', highlightthickness=0)
        self.canvas.pack()
        panel = ttk.Frame(root, padding=8)
        panel.pack(fill='x')
        self.start_button = ttk.Button(panel, text='Старт', command=self.toggle)
        self.start_button.pack(side='left', padx=4)
        ttk.Label(panel, text='Шаг, с:').pack(side='left')
        self.dt = tk.StringVar(value='3600')
        ttk.Entry(panel, textvariable=self.dt, width=10).pack(side='left', padx=4)
        self.speed = tk.DoubleVar(value=50)
        ttk.Scale(panel, from_=1, to=100, variable=self.speed).pack(side='left', padx=6)
        ttk.Button(panel, text='Открыть', command=self.open_file).pack(side='left', padx=4)
        ttk.Button(panel, text='Сохранить', command=self.save_file).pack(side='left', padx=4)
        self.time_label = tk.StringVar(value='0 суток')
        ttk.Label(panel, textvariable=self.time_label).pack(side='right')
        self.diagnostics = tk.StringVar()
        ttk.Label(root, textvariable=self.diagnostics, justify='left', wraplength=880).pack(padx=10, pady=8)
        root.protocol('WM_DELETE_WINDOW', self.close)
        self.load(Path(__file__).resolve().with_name('Один_спутник.txt'))

    def stop(self):
        self.running = False
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.start_button.configure(text='Старт')

    def toggle(self):
        if self.running:
            self.stop()
        elif self.objects:
            self.running = True
            self.start_button.configure(text='Пауза')
            self.tick()

    def load(self, path):
        self.stop()
        try:
            objects = files.read_space_objects_data_from_file(path)
            for body in objects:
                self.root.winfo_rgb(body.color)
        except (OSError, ValueError, tk.TclError) as error:
            messagebox.showerror('Ошибка файла', str(error), parent=self.root)
            return
        self.objects = objects
        self.canvas.delete('all')
        radius = max(math.hypot(body.x, body.y) for body in objects)
        visuals.calculate_scale_factor(radius * 2)
        for body in objects:
            visuals.create_body_image(self.canvas, body)
        visuals.update_system_name(self.canvas, Path(path).stem)
        stars = [body for body in objects if isinstance(body, physics.Star)]
        self.center = max(stars or objects, key=lambda body: body.m)
        self.initial_areas = {id(body): physics.calculate_areal_velocity(body, self.center)
                              for body in objects if body is not self.center}
        self.max_errors = {key: 0.0 for key in self.initial_areas}
        self.time = 0.0
        self.update_diagnostics()

    def update_diagnostics(self):
        self.time_label.set(f'{self.time / 86400:.2f} суток')
        lines = []
        for i, body in enumerate(self.objects, 1):
            if body is self.center:
                continue
            omega = physics.calculate_angular_velocity(body, self.center)
            area = physics.calculate_areal_velocity(body, self.center)
            initial = self.initial_areas[id(body)]
            if initial != 0:
                error = abs((area-initial) / initial)
                self.max_errors[id(body)] = max(self.max_errors[id(body)], error)
                deviation = f'{100*self.max_errors[id(body)]:.3g}%'
            else:
                deviation = 'не определено при нулевой начальной скорости площадей'
            lines.append(f'Тело {i}: ω = {omega:.5g} рад/с; dS/dt = {area:.5g} м²/с; '
                         f'макс. отклонение dS/dt: {deviation}')
        if len(self.objects) > 2:
            lines.append('При нескольких притягивающих телах возможны отклонения от закона Кеплера.')
        self.diagnostics.set('\n'.join(lines))

    def tick(self):
        self.after_id = None
        if not self.running:
            return
        try:
            step = float(self.dt.get().replace(',', '.'))
            physics.recalculate_space_objects_positions(self.objects, step)
            self.time += step
            for body in self.objects:
                visuals.update_object_position(self.canvas, body)
            self.update_diagnostics()
        except (ValueError, OverflowError, ZeroDivisionError, tk.TclError) as error:
            self.stop()
            messagebox.showerror('Ошибка расчёта', str(error), parent=self.root)
            return
        self.after_id = self.root.after(max(1, 101-int(self.speed.get())), self.tick)

    def open_file(self):
        self.stop()
        path = filedialog.askopenfilename(parent=self.root, filetypes=[('Текст', '*.txt')])
        if path:
            self.load(path)

    def save_file(self):
        self.stop()
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension='.txt',
                                          filetypes=[('Текст', '*.txt')])
        if path:
            try:
                files.write_space_objects_data_to_file(path, self.objects)
            except OSError as error:
                messagebox.showerror('Ошибка сохранения', str(error), parent=self.root)

    def close(self):
        self.stop()
        self.root.destroy()


if __name__ == '__main__':
    root = tk.Tk()
    SolarApp(root)
    root.mainloop()
