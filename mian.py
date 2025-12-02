import tkinter as tk
from tkinter import ttk, messagebox
import units_data  # модуль с данными о единицах измерения
import converters  # модуль с функциями конвертации

DEFAULT_WIDTH = 480
DEFAULT_HEIGHT = 220


class UnitConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Конвертер физических величин")
        self.geometry(f"{DEFAULT_WIDTH}x{DEFAULT_HEIGHT}")
        self.minsize(480, 220)
        self.maxsize(960, 440)

        self.configure(bg="#2b2b2b")  # цвет фона окна

        # Настройка стилей
        style = ttk.Style(self)
        style.theme_use('clam')

        # Стиль кнопок
        style.configure("TButton",
                        background="#0078D7",  # синий фон
                        foreground="white",  # белый текст
                        font=("Segoe UI", 10, "bold"),
                        padding=6)
        style.map("TButton",
                  foreground=[('active', 'white')],  # текст при наведении
                  background=[('active', '#005a9e')])  # фон при наведении

        # Стиль поля ввода
        style.configure("TEntry",
                        fieldbackground="white",  # цвет фона поля ввода
                        foreground="#2b2b2b",  # цвет текста
                        padding=4,
                        font=("Segoe UI", 10))

        # Стиль комбобоксов
        style.configure("TCombobox",
                        fieldbackground="white",  # цвет поля для ввода
                        background="white",  # основной фон
                        foreground="#2b2b2b",  # текст
                        arrowcolor="#2b2b2b",  # стрелка
                        padding=4,
                        font=("Segoe UI", 10))

        # Стиль меток (Label)
        style.configure("TLabel",
                        background="#2b2b2b",  # фон под текст
                        foreground="white",  # цвет текста
                        font=("Segoe UI", 10))

        # Стиль фреймов
        style.configure("TFrame",
                        background="#2b2b2b")

        self._create_menu()

        # фрейм с внутренними отступами
        container = ttk.Frame(self, padding=(10, 10, 10, 10))
        # растягивание по всему окну
        container.grid(row=0, column=0, sticky="nsew")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

        self._build_widgets(container)

        # Привязка клавиши Enter
        self.bind("<Return>", lambda event: self._on_convert())

    def _create_menu(self):
        menubar = tk.Menu(self)

        # "Файл"
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Выход", command=self.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        # "Настройки"
        settings_menu = tk.Menu(menubar, tearoff=0)
        settings_menu.add_command(
            label="Маленькое (480x220)", command=lambda: self._set_geometry(480, 220))
        settings_menu.add_command(
            label="Среднее (720x330)", command=lambda: self._set_geometry(720, 330))
        settings_menu.add_command(
            label="Большое (960x440)", command=lambda: self._set_geometry(960, 440))
        menubar.add_cascade(label="Настройки", menu=settings_menu)

        # "Справка"
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="О программе", command=self._show_about)
        menubar.add_cascade(label="Справка", menu=help_menu)

        self.config(menu=menubar)  # применение меню к окну

    # "О программе"
    def _show_about(self):
        messagebox.showinfo(
            "О программе", "Простой конвертер единиц\nРеализован на Tkinter")

    # Изменение размеров окна
    def _set_geometry(self, w, h):
        self.geometry(f"{w}x{h}")

    # Создание виджетов
    def _build_widgets(self, parent):
        pad = {"padx": 5, "pady": 5}  # отступы для всех виджетов

        # Метка и выбор категории
        ttk.Label(parent, text="Категория:").grid(
            row=0, column=0, sticky="w", **pad)
        self.category_var = tk.StringVar(value="Длина")
        categories = list(units_data.UNIT_CATEGORIES.keys())
        self.category_cb = ttk.Combobox(
            parent, values=categories, state="readonly", textvariable=self.category_var)
        self.category_cb.grid(row=0, column=1, sticky="ew", **pad)
        # обновление единиц при смене категории
        self.category_cb.bind("<<ComboboxSelected>>",
                              lambda e: self._update_units())

        # Метка и поле для значения
        ttk.Label(parent, text="Значение:").grid(
            row=1, column=0, sticky="w", **pad)
        self.value_entry = ttk.Entry(parent)
        self.value_entry.grid(row=1, column=1, sticky="ew", **pad)

        # Метка и комбобокс "Из единицы"
        ttk.Label(parent, text="Из единицы:").grid(
            row=2, column=0, sticky="w", **pad)
        self.unit_from_var = tk.StringVar()
        self.unit_from_cb = ttk.Combobox(
            parent, state="readonly", textvariable=self.unit_from_var)
        self.unit_from_cb.grid(row=2, column=1, sticky="ew", **pad)

        # Метка и комбобокс "В единицу"
        ttk.Label(parent, text="В единицу:").grid(
            row=3, column=0, sticky="w", **pad)
        self.unit_to_var = tk.StringVar()
        self.unit_to_cb = ttk.Combobox(
            parent, state="readonly", textvariable=self.unit_to_var)
        self.unit_to_cb.grid(row=3, column=1, sticky="ew", **pad)

        # Кнопка конвертации
        self.convert_btn = ttk.Button(
            parent, text="Конвертировать", command=self._on_convert)
        self.convert_btn.grid(
            row=4, column=0, columnspan=1, sticky="ew", **pad)

        # Результат конвертации
        self.result_var = tk.StringVar(value="")
        self.result_label = ttk.Label(
            parent, textvariable=self.result_var, font=("Segoe UI", 11, "bold"))
        self.result_label.grid(row=4, column=1, sticky="w", **pad)

        parent.grid_columnconfigure(1, weight=1)  # растяжение второго столбца
        self._update_units()  # инициализация единиц для выбранной категории

    # Обновление списка единиц при смене категории
    def _update_units(self):
        self.unit_from_var.set("")
        self.unit_to_var.set("")
        cat = self.category_var.get()
        units = units_data.UNIT_CATEGORIES[cat]
        if isinstance(units, dict):
            names = list(units.keys())
        else:
            names = list(units)
        self.unit_from_cb['values'] = names
        self.unit_to_cb['values'] = names
        if not self.unit_from_var.get() and names:
            self.unit_from_var.set(names[0])
        if not self.unit_to_var.get() and names:
            self.unit_to_var.set(names[1] if len(names) > 1 else names[0])

    # Основная функция конвертации
    def _on_convert(self):
        try:
            raw = self.value_entry.get().strip()  # читаем значение из поля ввода
            if raw == "":
                messagebox.showwarning(
                    "Внимание", "Введите значение для конвертации.")
                return
            try:
                value = float(raw)  # преобразуем в число
            except ValueError:
                messagebox.showerror("Ошибка", "Значение должно быть числом.")
                return

            # Получение категории и выбранных единиц
            category = self.category_var.get()
            unit_from = self.unit_from_var.get()
            unit_to = self.unit_to_var.get()
            if not unit_from or not unit_to:
                messagebox.showwarning(
                    "Внимание", "Выберите единицы измерения.")
                return

            # Проверка на отрицательные значения для длины, массы и скорости
            if category in ["Длина", "Масса", "Скорость"] and value < 0:
                messagebox.showwarning(
                    "Внимание", f"Значение для {category.lower()} не может быть отрицательным.")
                return

            # Выбор метода конвертации
            if category == "Температура":
                result = converters.convert_temperature(
                    value, unit_from, unit_to)
            else:
                units_dict = units_data.UNIT_CATEGORIES[category]
                result = converters.convert_linear(
                    value, unit_from, unit_to, units_dict)

            formatted = f"{result:.6g}"  # форматируем результат
            self.result_var.set(formatted + "  " + unit_to)
        except Exception as exc:
            messagebox.showerror(
                "Ошибка", f"Произошла непредвиденная ошибка:\n{exc}")


if __name__ == "__main__":
    app = UnitConverterApp()
    app.mainloop()
