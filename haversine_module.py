"""
Модуль для работы с библиотекой haversine
Демонстрация различных способов использования библиотеки для расчета расстояний
"""

from haversine import haversine

# Координаты городов (широта, долгота)
CITIES_COORDINATES = {
    "Москва": (55.7558, 37.6173),
    "Санкт-Петербург": (59.9343, 30.3351),
    "Новосибирск": (55.0084, 82.9357),
    "Екатеринбург": (56.8431, 60.6454),
    "Казань": (55.8304, 49.0661),
    "Нижний Новгород": (56.2965, 43.9361),
    "Сочи": (43.5855, 39.7231),
    "Владивосток": (43.1155, 131.8855)
}


def calculate_distance_km(point1, point2):
    """
    Рассчитывает расстояние между двумя точками в километрах
    
    Args:
        point1: Кортеж (широта, долгота) первой точки
        point2: Кортеж (широта, долгота) второй точки
    
    Returns:
        Расстояние в километрах
    """
    return haversine(point1, point2, unit='km')


def calculate_distance_miles(point1, point2):
    """
    Рассчитывает расстояние между двумя точками в милях
    
    Args:
        point1: Кортеж (широта, долгота) первой точки
        point2: Кортеж (широта, долгота) второй точки
    
    Returns:
        Расстояние в милях
    """
    return haversine(point1, point2, unit='mi')


def calculate_distance_meters(point1, point2):
    """
    Рассчитывает расстояние между двумя точками в метрах
    
    Args:
        point1: Кортеж (широта, долгота) первой точки
        point2: Кортеж (широта, долгота) второй точки
    
    Returns:
        Расстояние в метрах
    """
    return haversine(point1, point2, unit='m')


def get_city_coordinates(city_name):
    """
    Получает координаты города по его названию
    
    Args:
        city_name: Название города
    
    Returns:
        Кортеж (широта, долгота) или None, если город не найден
    """
    return CITIES_COORDINATES.get(city_name)


def distance_between_cities(city1_name, city2_name, unit='km'):
    """
    Рассчитывает расстояние между двумя городами
    
    Args:
        city1_name: Название первого города
        city2_name: Название второго города
        unit: Единица измерения ('km', 'miles', 'meters')
    
    Returns:
        Словарь с информацией о расстоянии или None, если город не найден
    """
    coord1 = get_city_coordinates(city1_name)
    coord2 = get_city_coordinates(city2_name)
    
    if coord1 is None:
        raise ValueError(f"Город '{city1_name}' не найден")
    if coord2 is None:
        raise ValueError(f"Город '{city2_name}' не найден")
    
    if unit == 'km':
        distance = calculate_distance_km(coord1, coord2)
    elif unit == 'miles':
        distance = calculate_distance_miles(coord1, coord2)
    elif unit == 'meters':
        distance = calculate_distance_meters(coord1, coord2)
    else:
        raise ValueError(f"Неизвестная единица измерения: {unit}")
    
    return {
        'city1': city1_name,
        'city2': city2_name,
        'distance': round(distance, 2),
        'unit': unit,
        'coordinates1': coord1,
        'coordinates2': coord2
    }


def get_all_cities():
    """Возвращает список всех доступных городов"""
    return list(CITIES_COORDINATES.keys())


# Примеры использования функций
if __name__ == "__main__":
    print("=" * 60)
    print("Демонстрация работы модуля haversine_module")
    print("=" * 60)
    print()
    
    # Пример 1: Расчет расстояния в километрах
    print("Пример 1: Расстояние Москва - Санкт-Петербург")
    result = distance_between_cities("Москва", "Санкт-Петербург", 'km')
    print(f"  {result['city1']} ↔ {result['city2']}: {result['distance']} {result['unit']}")
    print()
    
    # Пример 2: Расчет расстояния в милях
    print("Пример 2: Расстояние Москва - Владивосток")
    result = distance_between_cities("Москва", "Владивосток", 'miles')
    print(f"  {result['city1']} ↔ {result['city2']}: {result['distance']} {result['unit']}")
    print()
    
    # Пример 3: Прямое использование функции haversine
    print("Пример 3: Прямое использование haversine")
    moscow = (55.7558, 37.6173)
    spb = (59.9343, 30.3351)
    distance = haversine(moscow, spb, unit='km')
    print(f"  Расстояние между координатами: {round(distance, 2)} км")
    print()
    
    print("=" * 60)
    print("Все доступные города:")
    for city in get_all_cities():
        print(f"  - {city}")

