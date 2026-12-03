from datetime import datetime

# Wybrałem słownik (dict) dla pojedynczego pomiaru oraz listę (list)
# dla zbioru wszystkich pomiarów, ponieważ:
# 1. Słownik zapewnia czytelny dostęp do pól po nazwach kluczy ("datetime", "temperature")
#    zamiast polegania na indeksach, co ułatwia utrzymanie kodu.
# 2. Lista przechowuje pomiary w kolejności ich dodawania (kluczowe do analizy zmian
#    pomiędzy kolejnymi pomiarami) oraz pozwala na dynamiczne dodawanie nowych elementów.


def read_datetime(prompt: str) -> str:
    """Pobiera i waliduje datę oraz godzinę w formacie RRRR-MM-DD GG:MM."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Błąd: Pole daty i godziny nie może być puste.")
            continue
        try:
            datetime.strptime(value, "%Y-%m-%d %H:%M")
            return value
        except ValueError:
            print("Niepoprawny format daty i godziny. Użyj formatu RRRR-MM-DD GG:MM (np. 2026-10-02 08:00).")


def read_temperature(prompt: str) -> float:
    """Pobiera i waliduje temperaturę jako liczbę zmiennoprzecinkową."""
    while True:
        value = input(prompt).strip().replace(",", ".")
        if not value:
            print("Błąd: Pole temperatury nie może być puste.")
            continue
        try:
            return float(value)
        except ValueError:
            print("Podaj liczbę (np. 12.4 lub -3.5).")


def read_measurement() -> dict:
    """Tworzy pojedynczy rekord pomiaru na podstawie danych od użytkownika."""
    dt = read_datetime("Data i godzina (RRRR-MM-DD GG:MM): ")
    temp = read_temperature("Temperatura (°C): ")
    return {
        "datetime": dt,
        "temperature": temp,
    }


def add_measurement(measurements: list) -> None:
    """Dodaje nowy pomiar do listy wszystkich pomiarów."""
    measurement = read_measurement()
    measurements.append(measurement)
    print(f"Dodano pomiar: {measurement['datetime']} -> {measurement['temperature']:.1f} °C")


def show_measurements(measurements: list) -> None:
    """Wyświetla historię wszystkich zapisanych pomiarów."""
    if not measurements:
        print("\nHistoria pomiarów jest pusta.")
        return

    print("\n--- Historia pomiarów ---")
    for idx, item in enumerate(measurements, start=1):
        print(f"{idx}. {item['datetime']} | {item['temperature']:.2f} °C")


def calculate_statistics(measurements: list) -> dict | None:
    """Oblicza i zwraca słownik z podstawowymi statystykami temperatury."""
    if not measurements:
        return None

    temps = [item["temperature"] for item in measurements]
    min_temp = min(temps)
    max_temp = max(temps)

    return {
        "count": len(temps),
        "min": min_temp,
        "max": max_temp,
        "avg": sum(temps) / len(temps),
        "range": max_temp - min_temp,
    }


def calculate_changes(measurements: list) -> dict | None:
    """Oblicza i zwraca słownik z analizą zmian oraz trendu temperatury."""
    if len(measurements) < 2:
        return None

    deltas = []
    increases = 0
    decreases = 0
    no_changes = 0

    for i in range(1, len(measurements)):
        diff = measurements[i]["temperature"] - measurements[i - 1]["temperature"]
        deltas.append(diff)
        if diff > 0:
            increases += 1
        elif diff < 0:
            decreases += 1
        else:
            no_changes += 1

    max_increase = max((d for d in deltas if d > 0), default=0.0)
    max_decrease = min((d for d in deltas if d < 0), default=0.0)

    if increases > 0 and decreases == 0:
        trend = "rosnący"
    elif decreases > 0 and increases == 0:
        trend = "malejący"
    elif increases == 0 and decreases == 0:
        trend = "stały"
    else:
        trend = "mieszany (występują zarówno wzrosty, jak i spadki)"

    return {
        "max_increase": max_increase,
        "max_decrease": max_decrease,
        "increases": increases,
        "decreases": decreases,
        "no_changes": no_changes,
        "trend": trend,
    }


def show_summary(measurements: list) -> None:
    """Wyświetla pełne podsumowanie: statystyki oraz analizę zmian temperatury."""
    stats = calculate_statistics(measurements)
    if not stats:
        print("\nBrak pomiarów do wyświetlenia podsumowania.")
        return

    print("\n--- Statystyki ---")
    print(f"Liczba pomiarów: {stats['count']}")
    print(f"Minimum: {stats['min']:.1f} °C")
    print(f"Maksimum: {stats['max']:.1f} °C")
    print(f"Średnia: {stats['avg']:.2f} °C")
    print(f"Zakres: {stats['range']:.1f} °C")

    changes = calculate_changes(measurements)
    print("\n--- Analiza zmian temperatury ---")
    if not changes:
        print("Potrzeba co najmniej 2 pomiarów, aby przeanalizować zmiany.")
        return

    print(f"Największy wzrost: +{changes['max_increase']:.2f} °C" if changes["max_increase"] > 0 else "Największy wzrost: brak")
    print(f"Największy spadek: {changes['max_decrease']:.2f} °C" if changes["max_decrease"] < 0 else "Największy spadek: brak")
    print(f"Liczba wzrostów: {changes['increases']}")
    print(f"Liczba spadków: {changes['decreases']}")
    print(f"Liczba przypadków bez zmiany: {changes['no_changes']}")
    print(f"Ogólny trend: {changes['trend']}")


def main() -> None:
    measurements = []

    while True:
        print("\n=== DZIENNIK TEMPERATURY ===")
        print("1. Dodaj pomiar")
        print("2. Wyświetl historię")
        print("3. Pokaż podsumowanie (statystyki i analiza zmian)")
        print("0. Zakończ")

        choice = input("Wybierz opcję: ").strip()

        if choice == "1":
            add_measurement(measurements)
        elif choice == "2":
            show_measurements(measurements)
        elif choice == "3":
            show_summary(measurements)
        elif choice == "0":
            print("Zamykanie programu. Do widzenia!")
            break
        else:
            print("Nieznana opcja. Wybierz numer z menu (0-3).")


if __name__ == "__main__":
    main()