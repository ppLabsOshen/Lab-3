length_units = {
    "метры (m)": 1.0,
    "километры (km)": 1000.0,
    "сантиметры (cm)": 0.01,
    "миллиметры (mm)": 0.001,
    "мили (mi)": 1609.344,
}

mass_units = {
    "килограммы (kg)": 1.0,
    "граммы (g)": 0.001,
    "тонны (t)": 1000.0,
    "фунты (lb)": 0.45359237,
}

speed_units = {
    "м/с (m/s)": 1.0,
    "км/ч (km/h)": 1000.0 / 3600.0,
    "миль/ч (mph)": 1609.344 / 3600.0,
}

temperature_units = [
    "Celsius (°C)",
    "Fahrenheit (°F)",
    "Kelvin (K)",
]

UNIT_CATEGORIES = {
    "Длина": length_units,
    "Масса": mass_units,
    "Скорость": speed_units,
    "Температура": temperature_units,
}
