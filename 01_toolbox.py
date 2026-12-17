# Konstanten (Python nutzt GROSSBUCHSTABEN als Konvention für Konstanten)
APP_TITLE = 'Interaktive Konsolen-Toolbox'
ABSOLUTE_ZERO_CELSIUS = -273.15
RATE_EUR_TO_USD = 1.08
RATE_EUR_TO_GBP = 0.85
RATE_EUR_TO_CHF = 0.94


def read_valid_float(prompt: str) -> float:
    """Hilfsfunktion zum sicheren Einlesen einer Kommazahl (fängt ungültige Eingaben ab)."""
    while True:
        # input() gibt direkt einen str zurück; .replace(',', '.') erlaubt deutsche Kommas
        raw_input = input(prompt).strip().replace(',', '.')
        try:
            return float(raw_input)
        except ValueError:
            print(f'Ungültige Eingabe "{raw_input}"! Bitte gib eine gültige Zahl ein.')


def run_calculator() -> None:
    """Feature 1: Taschenrechner mit match-case & Division-durch-Null-Schutz."""
    print('\n--- TASCHENRECHNER ---')

    number1 = read_valid_float('Bitte gib die erste Zahl ein: ')
    number2 = read_valid_float('Bitte gib die zweite Zahl ein: ')
    operator_symbol = input('Bitte gib einen Operator ein (+, -, *, /, %): ').strip()

    match operator_symbol:
        case '+':
            print(f'Ergebnis: {number1} + {number2} = {number1 + number2:.2f}')
        case '-':
            print(f'Ergebnis: {number1} - {number2} = {number1 - number2:.2f}')
        case '*':
            print(f'Ergebnis: {number1} * {number2} = {number1 * number2:.2f}')
        case '/':
            if number2 == 0:
                print('Fehler: Division durch Null ist nicht erlaubt!')
            else:
                print(f'Ergebnis: {number1} / {number2} = {number1 / number2:.2f}')
        case '%':
            if number2 == 0:
                print('Fehler: Modulo durch Null ist nicht erlaubt!')
            else:
                print(f'Ergebnis: {number1} % {number2} = {number1 % number2:.2f}')
        case _:
            print(f'Fehler: Unbekannter Operator "{operator_symbol}". Erlaubt sind: +, -, *, /, %')


def run_temperature_converter() -> None:
    """Feature 2: Bidirektionaler Temperatur-Umrechner (Celsius <-> Fahrenheit)."""
    print('\n--- TEMPERATUR-UMRECHNER ---')
    print('1. Celsius (°C) -> Fahrenheit (°F)')
    print('2. Fahrenheit (°F) -> Celsius (°C)')
    direction = input('Richtung wählen (1 oder 2): ').strip()

    if direction == '1':
        celsius = read_valid_float('Temperatur in °C eingeben: ')
        if celsius < ABSOLUTE_ZERO_CELSIUS:
            print(f'Hinweis: Wert liegt unter dem absoluten Nullpunkt ({ABSOLUTE_ZERO_CELSIUS} °C).')
        fahrenheit = (celsius * 9 / 5) + 32
        print(f'{celsius:.2f} °C = {fahrenheit:.2f} °F')
    elif direction == '2':
        fahrenheit = read_valid_float('Temperatur in °F eingeben: ')
        celsius = (fahrenheit - 32) * 5 / 9
        print(f'{fahrenheit:.2f} °F = {celsius:.2f} °C')
    else:
        print(f'Fehler: Ungültige Auswahl "{direction}". Bitte 1 oder 2 wählen.')


def run_currency_converter() -> None:
    """Feature 3: Währungsrechner (EUR -> USD, GBP, CHF)."""
    print('\n--- WÄHRUNGSRECHNER (EUR) ---')
    euros = read_valid_float('Betrag in EUR eingeben: ')

    if euros < 0:
        print('Fehler: Der Geldbetrag darf nicht negativ sein!')
        return

    currency = input('Zielwährung wählen (USD, GBP, CHF): ').strip().upper()

    # In Python lässt sich die Umrechnung sogar noch eleganter über ein Dictionary lösen!
    rates = {
        'USD': RATE_EUR_TO_USD,
        'GBP': RATE_EUR_TO_GBP,
        'CHF': RATE_EUR_TO_CHF,
    }

    if currency in rates:
        converted = euros * rates[currency]
        print(f'{euros:.2f} EUR = {converted:.2f} {currency}')
    else:
        print(f'Fehler: Unbekannte Währung "{currency}". Bitte USD, GBP oder CHF eingeben.')


def main() -> None:
    is_running = True

    print('====================================================')
    print(f'  Willkommen bei der {APP_TITLE}!')
    print('====================================================')

    while is_running:
        print('\n--- HAUPTMENÜ ---')
        print('1. Taschenrechner (+, -, *, /, %)')
        print('2. Temperatur-Umrechner (Celsius <-> Fahrenheit)')
        print('3. Währungsrechner (EUR -> USD, GBP, CHF)')
        print('0. Programm beenden')
        choice = input('Bitte wähle eine Option (0-3): ').strip()

        if choice == '1':
            run_calculator()
        elif choice == '2':
            run_temperature_converter()
        elif choice == '3':
            run_currency_converter()
        elif choice == '0':
            print(f'\nVielen Dank fürs Nutzen der {APP_TITLE}. Auf Wiedersehen!')
            is_running = False
        else:
            print(f'Fehler: Ungültige Auswahl "{choice}". Bitte gib 0, 1, 2 oder 3 ein.')


if __name__ == '__main__':
    main()
