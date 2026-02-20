"""
Демонстрация работы библиотеки haversine
Простой пример использования библиотеки для расчета расстояний между географическими точками

Библиотека haversine используется для вычисления расстояния между двумя точками
на поверхности Земли по их координатам (широта и долгота).
"""

from haversine import haversine

# Пример 1: Простой расчет расстояния между двумя точками
print("=" * 70)
print("ПРИМЕР 1: Расчет расстояния между двумя координатами")
print("=" * 70)

# Координаты Москвы (широта, долгота)
moscow = (55.7558, 37.6173)

# Координаты Санкт-Петербурга
spb = (59.9343, 30.3351)

# Расчет расстояния в километрах (по умолчанию)
distance_km = haversine(moscow, spb, unit='km')
print(f"Москва → Санкт-Петербург: {distance_km:.2f} км")

# Расчет расстояния в милях
distance_miles = haversine(moscow, spb, unit='mi')
print(f"Москва → Санкт-Петербург: {distance_miles:.2f} миль")

# Расчет расстояния в метрах
distance_meters = haversine(moscow, spb, unit='m')
print(f"Москва → Санкт-Петербург: {distance_meters:.0f} метров")
print()

# Пример 2: Расчет расстояний между несколькими городами
print("=" * 70)
print("ПРИМЕР 2: Расчет расстояний между несколькими городами")
print("=" * 70)

cities = {
    "Москва": (55.7558, 37.6173),
    "Санкт-Петербург": (59.9343, 30.3351),
    "Новосибирск": (55.0084, 82.9357),
    "Екатеринбург": (56.8431, 60.6454),
    "Казань": (55.8304, 49.0661),
    "Владивосток": (43.1155, 131.8855)
}

# Расчет расстояний от Москвы до всех остальных городов
moscow_coords = cities["Москва"]
print(f"\nРасстояния от Москвы до других городов:")
print("-" * 70)

for city_name, city_coords in cities.items():
    if city_name != "Москва":
        distance = haversine(moscow_coords, city_coords, unit='km')
        print(f"  Москва → {city_name}: {distance:.2f} км")
print()

# Пример 3: Использование функции для создания калькулятора расстояний
print("=" * 70)
print("ПРИМЕР 3: Функция-калькулятор расстояний")
print("=" * 70)

def calculate_distance(city1_name, city2_name, cities_dict, unit='km'):
    """
    Рассчитывает расстояние между двумя городами
    
    Args:
        city1_name: Название первого города
        city2_name: Название второго города
        cities_dict: Словарь с координатами городов
        unit: Единица измерения ('km', 'mi', 'm')
    
    Returns:
        Расстояние между городами
    """
    if city1_name not in cities_dict:
        raise ValueError(f"Город '{city1_name}' не найден")
    if city2_name not in cities_dict:
        raise ValueError(f"Город '{city2_name}' не найден")
    
    coord1 = cities_dict[city1_name]
    coord2 = cities_dict[city2_name]
    
    distance = haversine(coord1, coord2, unit=unit)
    return distance

# Использование функции
print("\nПримеры использования функции calculate_distance:")
print("-" * 70)

examples = [
    ("Москва", "Санкт-Петербург"),
    ("Москва", "Владивосток"),
    ("Новосибирск", "Екатеринбург"),
    ("Казань", "Санкт-Петербург")
]

for city1, city2 in examples:
    distance = calculate_distance(city1, city2, cities, unit='km')
    print(f"  {city1} ↔ {city2}: {distance:.2f} км")
print()

# Пример 4: Демонстрация различных единиц измерения
print("=" * 70)
print("ПРИМЕР 4: Различные единицы измерения")
print("=" * 70)

point_a = cities["Москва"]
point_b = cities["Владивосток"]

print(f"\nРасстояние Москва ↔ Владивосток в разных единицах:")
print("-" * 70)
print(f"  Километры: {haversine(point_a, point_b, unit='km'):.2f} км")
print(f"  Мили:      {haversine(point_a, point_b, unit='mi'):.2f} миль")
print(f"  Метры:     {haversine(point_a, point_b, unit='m'):.0f} м")
print()

# Пример 5: Сравнение расстояний
print("=" * 70)
print("ПРИМЕР 5: Сравнение расстояний")
print("=" * 70)

print("\nНахождение ближайшего и дальнего города от Москвы:")
print("-" * 70)

distances_from_moscow = []
for city_name, city_coords in cities.items():
    if city_name != "Москва":
        distance = haversine(moscow_coords, city_coords, unit='km')
        distances_from_moscow.append((city_name, distance))

# Сортировка по расстоянию
distances_from_moscow.sort(key=lambda x: x[1])

print(f"  Ближайший город: {distances_from_moscow[0][0]} ({distances_from_moscow[0][1]:.2f} км)")
print(f"  Дальний город:   {distances_from_moscow[-1][0]} ({distances_from_moscow[-1][1]:.2f} км)")
print()

print("=" * 70)
print("Демонстрация завершена!")
print("=" * 70)
print("\nБиблиотека haversine позволяет:")
print("  • Рассчитывать расстояния между географическими точками")
print("  • Использовать различные единицы измерения (км, мили, метры)")
print("  • Работать с координатами в формате (широта, долгота)")
print("  • Получать точные результаты с учетом сферической формы Земли")

