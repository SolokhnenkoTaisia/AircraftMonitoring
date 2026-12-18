"""Модуль для выполнения запросов к базе данных PostgreSQL."""

from psycopg2.extras import RealDictCursor

from src.database.db_creator import get_connection


class DBManager:
    """Класс для получения и обработки данных о воздушных судах."""

    def _fetch_all(self, query: str, params: tuple = ()) -> list[dict]:
        """Выполняет SQL-запрос и возвращает все найденные записи."""
        connection = get_connection()
        try:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]
        finally:
            connection.close()

    def _fetch_one(self, query: str, params: tuple = ()) -> dict | None:
        """Выполняет SQL-запрос и возвращает одну запись."""
        connection = get_connection()
        try:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(query, params)
                row = cursor.fetchone()
                return dict(row) if row else None
        finally:
            connection.close()

    def get_countries_and_aeroplanes_count(self) -> list[dict]:
        """Возвращает страны и количество воздушных судов в каждой из них."""
        query = """
            SELECT
                c.name AS country,
                COUNT(a.id) AS aeroplanes_count
            FROM countries c
            LEFT JOIN aeroplanes a ON c.id = a.country_id
            GROUP BY c.id, c.name
            ORDER BY c.name;
        """
        return self._fetch_all(query)

    def get_all_aeroplanes(self) -> list[dict]:
        """Возвращает все воздушные суда с названиями стран."""
        query = """
            SELECT
                a.*,
                c.name AS country_name
            FROM aeroplanes a
            JOIN countries c ON a.country_id = c.id
            ORDER BY a.id;
        """
        return self._fetch_all(query)

    def get_avg_speed(self) -> dict | None:
        """Возвращает среднюю скорость всех воздушных судов."""
        query = """
            SELECT AVG(velocity) AS average_speed
            FROM aeroplanes
            WHERE velocity IS NOT NULL;
        """
        return self._fetch_one(query)

    def get_aeroplanes_with_higher_speed(self) -> list[dict]:
        """Возвращает воздушные суда со скоростью выше средней."""
        query = """
            SELECT *
            FROM aeroplanes
            WHERE velocity > (
                SELECT AVG(velocity)
                FROM aeroplanes
                WHERE velocity IS NOT NULL
            )
            ORDER BY velocity DESC;
        """
        return self._fetch_all(query)

    def get_aeroplanes_with_keyword(self, keyword: str) -> list[dict]:
        """Ищет воздушные суда по ключевому слову в позывном."""
        query = """
            SELECT *
            FROM aeroplanes
            WHERE callsign ILIKE %s
            ORDER BY callsign;
        """
        return self._fetch_all(query, (f"%{keyword}%",))
