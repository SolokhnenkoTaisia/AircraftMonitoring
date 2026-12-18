"""Модуль для создания таблиц и сохранения данных в PostgreSQL."""

import psycopg2
from psycopg2.extras import execute_values

from src.utils.config import get_database_config


def get_connection():
    """Создаёт и возвращает подключение к PostgreSQL."""
    return psycopg2.connect(**get_database_config())


def create_tables(connection) -> None:
    """Создаёт таблицы стран и воздушных судов, если их нет."""

    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS countries (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE,
                country_code VARCHAR(5),
                latitude DOUBLE PRECISION NOT NULL,
                longitude DOUBLE PRECISION NOT NULL,
                min_lat DOUBLE PRECISION NOT NULL,
                max_lat DOUBLE PRECISION NOT NULL,
                min_lon DOUBLE PRECISION NOT NULL,
                max_lon DOUBLE PRECISION NOT NULL
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS aeroplanes (
                id SERIAL PRIMARY KEY,
                country_id INTEGER NOT NULL
                    REFERENCES countries(id),
                icao24 VARCHAR(6) NOT NULL,
                callsign VARCHAR(20),
                origin_country VARCHAR(100),
                time_position BIGINT,
                last_contact BIGINT,
                longitude DOUBLE PRECISION,
                latitude DOUBLE PRECISION,
                baro_altitude DOUBLE PRECISION,
                on_ground BOOLEAN,
                velocity DOUBLE PRECISION,
                true_track DOUBLE PRECISION,
                vertical_rate DOUBLE PRECISION,
                geo_altitude DOUBLE PRECISION,
                squawk VARCHAR(10),
                UNIQUE (country_id, icao24)
            );
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_aeroplanes_country_id
            ON aeroplanes(country_id);
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_aeroplanes_callsign
            ON aeroplanes(callsign);
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_aeroplanes_velocity
            ON aeroplanes(velocity);
        """)

    connection.commit()


def save_countries(connection, countries: list[dict]) -> dict:
    """Сохраняет страны и возвращает соответствие названий их ID."""

    country_ids = {}

    with connection.cursor() as cursor:
        for country in countries:
            cursor.execute(
                """
                INSERT INTO countries (
                    name, country_code, latitude, longitude,
                    min_lat, max_lat, min_lon, max_lon
                )
                VALUES (
                    %(name)s, %(country_code)s, %(latitude)s,
                    %(longitude)s, %(min_lat)s, %(max_lat)s,
                    %(min_lon)s, %(max_lon)s
                )
                ON CONFLICT (name) DO UPDATE SET
                    country_code = EXCLUDED.country_code,
                    latitude = EXCLUDED.latitude,
                    longitude = EXCLUDED.longitude,
                    min_lat = EXCLUDED.min_lat,
                    max_lat = EXCLUDED.max_lat,
                    min_lon = EXCLUDED.min_lon,
                    max_lon = EXCLUDED.max_lon
                RETURNING id;
                """,
                country,
            )

            country_ids[country["name"]] = cursor.fetchone()[0]

    connection.commit()

    print(f"Сохранено стран: {len(country_ids)}")

    return country_ids


def save_aircraft(
    connection,
    country_id: int,
    aircraft_list: list[dict],
) -> int:
    """Сохраняет воздушные суда и обновляет существующие записи."""

    if not aircraft_list:
        return 0

    values = [
        (
            country_id,
            aircraft["icao24"],
            aircraft["callsign"],
            aircraft["origin_country"],
            aircraft["time_position"],
            aircraft["last_contact"],
            aircraft["longitude"],
            aircraft["latitude"],
            aircraft["baro_altitude"],
            aircraft["on_ground"],
            aircraft["velocity"],
            aircraft["true_track"],
            aircraft["vertical_rate"],
            aircraft["geo_altitude"],
            aircraft["squawk"],
        )
        for aircraft in aircraft_list
    ]

    query = """
        INSERT INTO aeroplanes (
            country_id, icao24, callsign, origin_country,
            time_position, last_contact, longitude, latitude,
            baro_altitude, on_ground, velocity, true_track,
            vertical_rate, geo_altitude, squawk
        )
        VALUES %s
        ON CONFLICT (country_id, icao24) DO UPDATE SET
            callsign = EXCLUDED.callsign,
            origin_country = EXCLUDED.origin_country,
            time_position = EXCLUDED.time_position,
            last_contact = EXCLUDED.last_contact,
            longitude = EXCLUDED.longitude,
            latitude = EXCLUDED.latitude,
            baro_altitude = EXCLUDED.baro_altitude,
            on_ground = EXCLUDED.on_ground,
            velocity = EXCLUDED.velocity,
            true_track = EXCLUDED.true_track,
            vertical_rate = EXCLUDED.vertical_rate,
            geo_altitude = EXCLUDED.geo_altitude,
            squawk = EXCLUDED.squawk;
    """

    with connection.cursor() as cursor:
        execute_values(cursor, query, values, page_size=500)

    connection.commit()

    print(f"Сохранено воздушных судов: {len(values)}")

    return len(values)
