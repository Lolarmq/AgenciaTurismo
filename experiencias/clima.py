import requests

def obtener_clima(latitud, longitud):
    url = 'https://api.open-meteo.com/v1/forecast'

    parametros = {
        'latitude': float(latitud),
        'longitude': float(longitud),
        'daily': 'temperature_2m_max,temperature_2m_min,weather_code',
        'forecast_days': 14,
        'timezone': 'America/Santiago'
    }

    try:
        respuesta = requests.get(url, params=parametros, timeout=5)
        respuesta.raise_for_status()
        datos = respuesta.json()

        dias = datos['daily']

        condiciones = {
            0: 'Despejado',
            1: 'Mayormente despejado',
            2: 'Parcialmente nublado',
            3: 'Nublado',
            45: 'Niebla',
            48: 'Niebla con escarcha',
            51: 'Llovizna ligera',
            53: 'Llovizna moderada',
            55: 'Llovizna intensa',
            61: 'Lluvia ligera',
            63: 'Lluvia moderada',
            65: 'Lluvia intensa',
            71: 'Nieve ligera',
            73: 'Nieve moderada',
            75: 'Nieve intensa',
            80: 'Chubascos ligeros',
            81: 'Chubascos moderados',
            82: 'Chubascos intensos',
            95: 'Tormenta eléctrica'
        }

        pronostico = []

        for i in range(len(dias['time'])):
            codigo = dias['weather_code'][i]

            pronostico.append({
                'fecha': dias['time'][i],
                'maxima': dias['temperature_2m_max'][i],
                'minima': dias['temperature_2m_min'][i],
                'condicion': condiciones.get(codigo, 'Condición no disponible')
            })

        return pronostico

    except (requests.RequestException, KeyError, TypeError, ValueError):
        return None