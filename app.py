from flask import Flask, render_template, request, jsonify
from haversine import haversine
from haversine_module import distance_between_cities, get_all_cities, get_city_coordinates
import json
import os

app = Flask(__name__)

# База данных городов (координаты: широта, долгота)
CITIES_DB = {
    "Москва": {
        "name": "Москва",
        "description": "Столица России, крупнейший город страны. Расположена на реке Москве.",
        "coordinates": (55.7558, 37.6173),
        "population": "12.5 млн человек"
    },
    "Санкт-Петербург": {
        "name": "Санкт-Петербург",
        "description": "Второй по величине город России, культурная столица. Основан Петром I в 1703 году.",
        "coordinates": (59.9343, 30.3351),
        "population": "5.4 млн человек"
    },
    "Новосибирск": {
        "name": "Новосибирск",
        "description": "Крупнейший город Сибири, научный и промышленный центр.",
        "coordinates": (55.0084, 82.9357),
        "population": "1.6 млн человек"
    },
    "Екатеринбург": {
        "name": "Екатеринбург",
        "description": "Крупный промышленный и культурный центр Урала.",
        "coordinates": (56.8431, 60.6454),
        "population": "1.5 млн человек"
    },
    "Казань": {
        "name": "Казань",
        "description": "Столица Республики Татарстан, один из старейших городов России.",
        "coordinates": (55.8304, 49.0661),
        "population": "1.2 млн человек"
    },
    "Нижний Новгород": {
        "name": "Нижний Новгород",
        "description": "Крупный город на Волге, важный промышленный центр.",
        "coordinates": (56.2965, 43.9361),
        "population": "1.2 млн человек"
    }
}

def load_cities():
    """Загрузка городов из файла, если он существует"""
    if os.path.exists('cities.json'):
        with open('cities.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return CITIES_DB

def save_cities(cities):
    """Сохранение городов в файл"""
    with open('cities.json', 'w', encoding='utf-8') as f:
        json.dump(cities, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    """Главная страница - список всех городов"""
    cities = load_cities()
    return render_template('index.html', cities=cities)

@app.route('/city/<city_name>')
def city_page(city_name):
    """Страница отдельного города"""
    cities = load_cities()
    if city_name in cities:
        city = cities[city_name]
        return render_template('city.html', city=city, all_cities=cities)
    return "Город не найден", 404

@app.route('/distance', methods=['POST'])
def calculate_distance():
    """API для расчета расстояния между двумя городами"""
    cities = load_cities()
    data = request.get_json()
    
    city1_name = data.get('city1')
    city2_name = data.get('city2')
    
    if not city1_name or not city2_name:
        return jsonify({"error": "Не указаны оба города"}), 400
    
    if city1_name not in cities or city2_name not in cities:
        return jsonify({"error": "Один из городов не найден"}), 404
    
    city1 = cities[city1_name]
    city2 = cities[city2_name]
    
    # Расчет расстояния с помощью haversine
    distance_km = haversine(
        city1['coordinates'],
        city2['coordinates'],
        unit='km'
    )
    
    distance_miles = haversine(
        city1['coordinates'],
        city2['coordinates'],
        unit='mi'
    )
    
    return jsonify({
        "city1": city1_name,
        "city2": city2_name,
        "distance_km": round(distance_km, 2),
        "distance_miles": round(distance_miles, 2),
        "coordinates1": city1['coordinates'],
        "coordinates2": city2['coordinates']
    })

@app.route('/add_city', methods=['POST'])
def add_city():
    """Добавление нового города"""
    cities = load_cities()
    data = request.get_json()
    
    name = data.get('name')
    description = data.get('description', '')
    lat = data.get('latitude')
    lon = data.get('longitude')
    population = data.get('population', '')
    
    if not name or lat is None or lon is None:
        return jsonify({"error": "Не указаны обязательные поля"}), 400
    
    cities[name] = {
        "name": name,
        "description": description,
        "coordinates": (float(lat), float(lon)),
        "population": population
    }
    
    save_cities(cities)
    return jsonify({"success": True, "city": cities[name]})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


