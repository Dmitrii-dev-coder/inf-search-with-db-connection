"""
Модуль вспомогательных функций.

Содержит утилиты для форматирования вывода, создания таблиц
и других повторяющихся операций.
"""

from rich.table import Table


def create_aeroplanes_table(title):
    """
    Создать таблицу rich для отображения данных о самолётах.

    Создаёт таблицу с настроенными колонками для отображения
    информации о воздушных судах.

    Args:
        title (str): заголовок таблицы.

    Returns:
        Table: настроенный объект rich Table.
    """
    table = Table(title=title)
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Позывной[/bold]", width=12)
    table.add_column("[bold]Страна[/bold]", width=8)
    table.add_column("[bold]Широта[/bold]", justify="right", width=10)
    table.add_column("[bold]Долгота[/bold]", justify="right", width=11)
    table.add_column("[bold]Скорость[/bold]", justify="right", style="green", width=10)
    table.add_column("[bold]Высота[/bold]", justify="right", style="yellow", width=10)
    return table


def create_speed_table(title):
    """
    Создать таблицу rich для отображения данных о скорости самолётов.

    Создаёт таблицу с настроенными колонками для отображения
    информации о воздушных судах без координат.

    Args:
        title (str): заголовок таблицы.

    Returns:
        Table: настроенный объект rich Table.
    """
    table = Table(title=title)
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Позывной[/bold]", width=12)
    table.add_column("[bold]Страна[/bold]", width=8)
    table.add_column("[bold]Скорость[/bold]", justify="right", style="green", width=10)
    table.add_column("[bold]Высота[/bold]", justify="right", style="yellow", width=10)
    return table


def create_countries_table(title):
    """
    Создать таблицу rich для отображения данных о странах.

    Создаёт таблицу с настроенными колонками для отображения
    информации о странах и количестве самолётов.

    Args:
        title (str): заголовок таблицы.

    Returns:
        Table: настроенный объект rich Table.
    """
    table = Table(title=title)
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Страна[/bold]", width=30)
    table.add_column("[bold]Код[/bold]", width=8)
    table.add_column("[bold]Самолётов[/bold]", justify="right", style="green", width=12)
    return table


def format_callsign(callsign):
    """
    Форматировать позывной самолёта для отображения.

    Если позывной пустой, возвращает прочерк.

    Args:
        callsign (str): позывной самолёта.

    Returns:
        str: отформатированный позывной или прочерк.
    """
    return callsign if callsign else "[dim]-[/dim]"
