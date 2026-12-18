"""Главный модуль проекта AircraftMonitoring."""

from src.database.db_manager import DBManager


def main() -> None:
    """Демонстрирует работу всех методов DBManager."""
    manager = DBManager()

    print("\n=== 1. Количество самолётов по странам ===")
    countries = manager.get_countries_and_aeroplanes_count()
    for country in countries:
        print(f"{country['country']}: " f"{country['aeroplanes_count']} самолётов")

    print("\n=== 2. Все воздушные суда ===")
    aircraft = manager.get_all_aeroplanes()
    print(f"Всего найдено: {len(aircraft)}")
    if aircraft:
        print("Пример записи:", aircraft[0])

    print("\n=== 3. Средняя скорость ===")
    average = manager.get_avg_speed()
    if average and average["average_speed"] is not None:
        print(f"Средняя скорость: {average['average_speed']:.2f} м/с")
    else:
        print("Данные о скорости отсутствуют.")

    print("\n=== 4. Самолёты быстрее средней скорости ===")
    faster = manager.get_aeroplanes_with_higher_speed()
    print(f"Найдено: {len(faster)}")
    if faster:
        print("Пример записи:", faster[0])

    print("\n=== 5. Поиск по ключевому слову ===")
    keyword = input("Введите часть позывного (например, UAL): ")
    found = manager.get_aeroplanes_with_keyword(keyword)
    print(f"Найдено: {len(found)}")
    for plane in found[:10]:
        print(plane["icao24"], plane["callsign"])


if __name__ == "__main__":
    main()
