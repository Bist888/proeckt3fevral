"""
Пример использования библиотеки haversine для расчета расстояний между городами
Аналогично примеру учителя, но с использованием библиотеки haversine вместо другой библиотеки

Демонстрирует различные способы использования библиотеки haversine
"""

from haversine import haversine
from haversine_module import distance_between_cities, get_all_cities

def calculate_distance(city1_name, city2_name):
    """
    Рассчитывает расстояние между двумя городами
    Использует функции из модуля haversine_module
    
    Args:
        city1_name: Название первого города
        city2_name: Название второго города
    
    Returns:
        Словарь с информацией о расстоянии
    """
    # Используем функцию из модуля для расчета в км
    result_km = distance_between_cities(city1_name, city2_name, 'km')
    # Рассчитываем также в милях
    result_miles = distance_between_cities(city1_name, city2_name, 'miles')
    
    return {
        'city1': result_km['city1'],
        'city2': result_km['city2'],
        'distance_km': result_km['distance'],
        'distance_miles': result_miles['distance'],
        'coordinates1': result_km['coordinates1'],
        'coordinates2': result_km['coordinates2']
    }

def print_distance_info(result):
    """Красиво выводит информацию о расстоянии"""
    print("=" * 60)
    print(f"Расстояние между городами:")
    print(f"  {result['city1']} ↔ {result['city2']}")
    print("-" * 60)
    print(f"Расстояние: {result['distance_km']} км ({result['distance_miles']} миль)")
    print(f"Координаты {result['city1']}: {result['coordinates1']}")
    print(f"Координаты {result['city2']}: {result['coordinates2']}")
    print("=" * 60)
    print()

if __name__ == "__main__":
    print("🌍 Пример использования библиотеки haversine")
    print("=" * 60)
    print()
    
    # Примеры расчетов
    examples = [
        ("Москва", "Санкт-Петербург"),
        ("Москва", "Владивосток"),
        ("Санкт-Петербург", "Сочи"),
        ("Новосибирск", "Екатеринбург")
    ]
    
    for city1, city2 in examples:
        try:
            result = calculate_distance(city1, city2)
            print_distance_info(result)
        except ValueError as e:
            print(f"Ошибка: {e}")
            print()
    
    # Интерактивный режим
    print("\n" + "=" * 60)
    print("Интерактивный режим")
    print("=" * 60)
    print("\nДоступные города:")
    cities = get_all_cities()
    for i, city in enumerate(cities, 1):
        print(f"  {i}. {city}")
    
    print("\nВведите названия двух городов для расчета расстояния:")
    print("(или 'exit' для выхода)")
    
    while True:
        try:
            city1 = input("\nГород 1: ").strip()
            if city1.lower() == 'exit':
                break
            
            city2 = input("Город 2: ").strip()
            if city2.lower() == 'exit':
                break
            
            result = calculate_distance(city1, city2)
            print_distance_info(result)
            
        except ValueError as e:
            print(f"Ошибка: {e}\n")
        except KeyboardInterrupt:
            print("\n\nВыход из программы...")
            break
    
    print("\nСпасибо за использование программы! 👋")

