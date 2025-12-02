# Конвертация для линейных величин
def convert_linear(value: float, from_unit: str, to_unit: str, units_dict: dict) -> float:
    factor_from = units_dict[from_unit] #коэффициент единицы к базовой
    factor_to = units_dict[to_unit]
    return value * factor_from / factor_to


# Температурные преобразования
def c_to_f(c: float) -> float:
    return c * 9.0 / 5.0 + 32.0

def f_to_c(f: float) -> float:
    return (f - 32.0) * 5.0 / 9.0

def c_to_k(c: float) -> float:
    return c + 273.15

def k_to_c(k: float) -> float:
    return k - 273.15

def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Конвертация температур между °C, °F и K."""
    if from_unit == to_unit:
        return value

    # Привести к Цельсию
    if from_unit == "Celsius (°C)":
        c = value
    elif from_unit == "Fahrenheit (°F)":
        c = f_to_c(value)
    elif from_unit == "Kelvin (K)":
        c = k_to_c(value)
    else:
        raise ValueError("Неизвестная единица температуры: " + str(from_unit))

    # Привести из Цельсия в целевую
    if to_unit == "Celsius (°C)":
        return c
    elif to_unit == "Fahrenheit (°F)":
        return c_to_f(c)
    elif to_unit == "Kelvin (K)":
        return c_to_k(c)
    else:
        raise ValueError("Неизвестная единица температуры: " + str(to_unit))
