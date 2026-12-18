"""Модуль для получения данных о воздушных судах через OpenSky API."""

import requests

OPENSKY_URL = "https://opensky-network.org/api/states/all"


def get_aircraft_by_country(country: dict) -> list[dict]:
    """Получает список воздушных судов в воздушном пространстве страны."""
    params = {
        "lamin": country["min_lat"],
        "lomin": country["min_lon"],
        "lamax": country["max_lat"],
        "lomax": country["max_lon"],
    }

    headers = {"User-Agent": "AircraftMonitoring/1.0"}

    response = requests.get(
        OPENSKY_URL,
        params=params,
        headers=headers,
        timeout=60,
    )
    response.raise_for_status()

    data = response.json()
    states = data.get("states") or []

    aircraft_list = []

    for state in states:
        aircraft = {
            "icao24": state[0],
            "callsign": state[1].strip() if state[1] else None,
            "origin_country": state[2],
            "time_position": state[3],
            "last_contact": state[4],
            "longitude": state[5],
            "latitude": state[6],
            "baro_altitude": state[7],
            "on_ground": state[8],
            "velocity": state[9],
            "true_track": state[10],
            "vertical_rate": state[11],
            "geo_altitude": state[13],
            "squawk": state[14],
            "country_name": country["name"],
        }

        aircraft_list.append(aircraft)

    print(f"{country['name']}: получено воздушных судов — " f"{len(aircraft_list)}")

    return aircraft_list
