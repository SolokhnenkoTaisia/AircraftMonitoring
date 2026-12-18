"""Тесты методов класса DBManager."""

from unittest.mock import MagicMock, patch

from src.database.db_manager import DBManager


@patch("src.database.db_manager.get_connection")
def test_get_countries_and_aeroplanes_count(mock_connection):
    """Проверяет получение количества самолётов по странам."""
    manager = DBManager()
    cursor = MagicMock()
    cursor.fetchall.return_value = [{"country": "Germany", "aeroplanes_count": 100}]

    connection = mock_connection.return_value
    connection.cursor.return_value.__enter__.return_value = cursor

    result = manager.get_countries_and_aeroplanes_count()

    assert result[0]["country"] == "Germany"
    assert result[0]["aeroplanes_count"] == 100
    connection.close.assert_called_once()


@patch("src.database.db_manager.get_connection")
def test_get_all_aeroplanes(mock_connection):
    """Проверяет получение списка воздушных судов."""
    manager = DBManager()
    cursor = MagicMock()
    cursor.fetchall.return_value = [{"icao24": "abc123", "callsign": "UAL100"}]

    connection = mock_connection.return_value
    connection.cursor.return_value.__enter__.return_value = cursor

    result = manager.get_all_aeroplanes()

    assert len(result) == 1
    assert result[0]["icao24"] == "abc123"


@patch("src.database.db_manager.get_connection")
def test_get_avg_speed(mock_connection):
    """Проверяет получение средней скорости."""
    manager = DBManager()
    cursor = MagicMock()
    cursor.fetchone.return_value = {"average_speed": 158.33}

    connection = mock_connection.return_value
    connection.cursor.return_value.__enter__.return_value = cursor

    result = manager.get_avg_speed()

    assert result["average_speed"] == 158.33


@patch("src.database.db_manager.get_connection")
def test_get_aeroplanes_with_higher_speed(mock_connection):
    """Проверяет получение самолётов быстрее средней скорости."""
    manager = DBManager()
    cursor = MagicMock()
    cursor.fetchall.return_value = [{"icao24": "abc123", "velocity": 200.0}]

    connection = mock_connection.return_value
    connection.cursor.return_value.__enter__.return_value = cursor

    result = manager.get_aeroplanes_with_higher_speed()

    assert len(result) == 1
    assert result[0]["velocity"] == 200.0


@patch("src.database.db_manager.get_connection")
def test_get_aeroplanes_with_keyword(mock_connection):
    """Проверяет поиск воздушных судов по ключевому слову."""
    manager = DBManager()
    cursor = MagicMock()
    cursor.fetchall.return_value = [{"icao24": "abc123", "callsign": "UAL100"}]

    connection = mock_connection.return_value
    connection.cursor.return_value.__enter__.return_value = cursor

    result = manager.get_aeroplanes_with_keyword("UAL")

    assert len(result) == 1
    assert result[0]["callsign"] == "UAL100"
    cursor.execute.assert_called_once()
    assert cursor.execute.call_args[0][1] == ("%UAL%",)
