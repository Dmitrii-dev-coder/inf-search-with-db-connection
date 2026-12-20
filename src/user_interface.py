"""
Модуль пользовательского интерфейса.

Содержит консольное меню с вариантами действий и вывод результатов
с использованием библиотеки rich для красивого форматирования.
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from src.db_manager import DBManager

console = Console()


def show_menu():
    """
    Отобразить главное меню программы.

    Выводит список доступных опций с номерами для выбора.
    """
    console.print(Panel.fit(
        "МЕНЮ ПРОГРАММЫ",
        title="[bold blue]Информационная система[/bold blue]",
        border_style="blue"
    ))
    console.print("")
    console.print("[bold green]1.[/bold green] Список стран и количество самолётов")
    console.print("[bold green]2.[/bold green] Список всех самолётов")
    console.print("[bold green]3.[/bold green] Средняя скорость самолётов")
    console.print("[bold green]4.[/bold green] Самолёты с высокой скоростью")
    console.print("[bold green]5.[/bold green] Поиск самолётов по ключевому слову")
    console.print("[bold green]0.[/bold green] Выход из программы")
    console.print("")


def show_countries_and_count(db_manager):
    """
    Отобразить список стран и количество самолётов в каждой.

    Вызывает метод get_countries_and_aeroplanes_count() и выводит
    результаты в виде таблицы.

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    console.print(Panel.fit(
        "Страны и количество самолётов",
        title="[bold cyan]Статистика[/bold cyan]",
        border_style="cyan"
    ))

    results = db_manager.get_countries_and_aeroplanes_count()

    if not results:
        console.print("[yellow]Нет данных[/yellow]")
        return

    table = Table(title="Страны и количество самолётов")
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Страна[/bold]")
    table.add_column("[bold]Код[/bold]", width=6)
    table.add_column("[bold]Самолётов[/bold]", justify="right", style="green")

    for idx, row in enumerate(results, 1):
        table.add_row(
            str(idx),
            row["name"],
            row["country_code"],
            str(row["aeroplanes_count"])
        )

    console.print(table)


def show_all_aeroplanes(db_manager):
    """
    Отобразить список всех самолётов.

    Вызывает метод get_all_aeroplanes() и выводит результаты в виде таблицы.

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    console.print(Panel.fit(
        "Список всех самолётов",
        title="[bold cyan]Все воздушные суда[/bold cyan]",
        border_style="cyan"
    ))

    results = db_manager.get_all_aeroplanes()

    if not results:
        console.print("[yellow]Нет данных[/yellow]")
        return

    table = Table(title="Самолёты (всего: {})".format(len(results)))
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Позывной[/bold]", width=12)
    table.add_column("[bold]Страна[/bold]", width=8)
    table.add_column("[bold]Широта[/bold]", justify="right", width=10)
    table.add_column("[bold]Долгота[/bold]", justify="right", width=11)
    table.add_column("[bold]Скорость[/bold]", justify="right", style="green", width=10)
    table.add_column("[bold]Высота[/bold]", justify="right", style="yellow", width=10)

    for idx, plane in enumerate(results[:50], 1):  # показываем первые 50
        callsign = plane["callsign"] if plane["callsign"] else "[dim]-[/dim]"
        table.add_row(
            str(idx),
            str(callsign),
            str(plane["country"]),
            f"{plane['latitude']:.2f}",
            f"{plane['longitude']:.2f}",
            f"{plane['velocity']:.1f}",
            f"{plane['altitude']:.0f}",
        )

    if len(results) > 50:
        console.print(f"\n[dim>... ещё {len(results) - 50} записей ...[/dim]")

    console.print(table)


def show_avg_speed(db_manager):
    """
    Отобразить среднюю скорость всех самолётов.

    Вызывает метод get_avg_speed() и выводит результат.

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    avg_speed = db_manager.get_avg_speed()

    console.print(Panel.fit(
        f"Средняя скорость: [bold green]{avg_speed:.2f}[/bold green] м/с",
        title="[bold cyan]Средняя скорость[/bold cyan]",
        border_style="cyan"
    ))


def show_high_speed_aeroplanes(db_manager):
    """
    Отобразить список самолётов со скоростью выше средней.

    Вызывает метод get_aeroplanes_with_higher_speed() и выводит
    результаты в виде таблицы.

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    console.print(Panel.fit(
        "Самолёты со скоростью выше средней",
        title="[bold cyan]Высокоскоростные самолёты[/bold cyan]",
        border_style="cyan"
    ))

    results, avg_speed = db_manager.get_aeroplanes_with_higher_speed()

    if not results:
        console.print("[yellow]Нет данных[/yellow]")
        return

    console.print(f"Средняя скорость: [bold]{avg_speed:.2f} м/с[/bold]")
    console.print("")

    table = Table(title="Самолёты выше средней скорости")
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Позывной[/bold]", width=12)
    table.add_column("[bold]Страна[/bold]", width=8)
    table.add_column("[bold]Скорость[/bold]", justify="right", style="green", width=10)
    table.add_column("[bold]Высота[/bold]", justify="right", style="yellow", width=10)

    for idx, plane in enumerate(results[:50], 1):
        callsign = plane["callsign"] if plane["callsign"] else "[dim]-[/dim]"
        table.add_row(
            str(idx),
            str(callsign),
            str(plane["country"]),
            f"{plane['velocity']:.1f}",
            f"{plane['altitude']:.0f}",
        )

    console.print(table)


def search_aeroplanes_by_keyword(db_manager):
    """
    Выполнить поиск самолётов по ключевому слову в позывном.

    Запрашивает у пользователя ключевое слово и вызывает метод
    get_aeroplanes_with_keyword().

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    console.print(Panel.fit(
        "Поиск самолётов по ключевому слову",
        title="[bold cyan]Поиск[/bold cyan]",
        border_style="cyan"
    ))

    keyword = console.input("Введите ключевое слово (например, 'ACA'): ").strip()

    if not keyword:
        console.print("[yellow]Ключевое слово не введено[/yellow]")
        return

    results = db_manager.get_aeroplanes_with_keyword(keyword)

    if not results:
        console.print(f"[yellow]Самолёты с позывным, содержащим '{keyword}', не найдены[/yellow]")
        return

    console.print(f"[green]Найдено {len(results)} самолётов[/green]")
    console.print("")

    table = Table(title="Результаты поиска")
    table.add_column("[bold]№[/bold]", style="dim", width=4)
    table.add_column("[bold]Позывной[/bold]", width=12)
    table.add_column("[bold]Страна[/bold]", width=8)
    table.add_column("[bold]Скорость[/bold]", justify="right", style="green", width=10)
    table.add_column("[bold]Высота[/bold]", justify="right", style="yellow", width=10)

    for idx, plane in enumerate(results[:50], 1):
        callsign = plane["callsign"] if plane["callsign"] else "[dim]-[/dim]"
        table.add_row(
            str(idx),
            str(callsign),
            str(plane["country"]),
            f"{plane['velocity']:.1f}",
            f"{plane['altitude']:.0f}",
        )

    console.print(table)


def run_interface(db_manager):
    """
    З��пустить циклический пользовательский интерфейс.

    Отображает меню и обрабатывает выбор пользователя до тех пор,
    пока не будет выбран выход (0).

    Args:
        db_manager (DBManager): экземпляр менеджера БД.
    """
    while True:
        show_menu()
        choice = console.input("Ваш выбор: ").strip()

        if choice == "1":
            show_countries_and_count(db_manager)
        elif choice == "2":
            show_all_aeroplanes(db_manager)
        elif choice == "3":
            show_avg_speed(db_manager)
        elif choice == "4":
            show_high_speed_aeroplanes(db_manager)
        elif choice == "5":
            search_aeroplanes_by_keyword(db_manager)
        elif choice == "0":
            console.print(Panel.fit(
                "Программа завершена",
                title="[bold red]До свидания![/bold red]",
                border_style="red"
            ))
            break
        else:
            console.print("[red]Неверный ввод. Попробуйте снова.[/red]")

        console.print("")
