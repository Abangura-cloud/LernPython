# === Exercise 1: Temperature (Computed @property + Validation Setter) ===
class Temperature:
    def __init__(self, initial_celsius: float = 20.0) -> None:
        self._celsius = 20.0
        self.celsius = initial_celsius  # Runs through @celsius.setter

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            print(f'Warnung: {value}°C liegt unter dem absoluten Nullpunkt (-273.15°C)! Wert unverändert.')
        else:
            self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return (self._celsius * 9 / 5) + 32


# === Exercise 2: UserAccount (Security Setter + Masked @property) ===
class UserAccount:
    def __init__(self, username: str, initial_password: str) -> None:
        self.username = username
        self._password = ''
        self.password = initial_password

    @property
    def masked_password(self) -> str:
        return '*' * len(self._password)

    @property
    def password(self) -> str:
        return self._password

    @password.setter
    def password(self, new_password: str) -> None:
        if len(new_password) < 8:
            print(f'Fehler für {self.username}: Passwort muss mindestens 8 Zeichen lang sein!')
        else:
            self._password = new_password
            print(f'Passwort für {self.username} erfolgreich aktualisiert.')


def main() -> None:
    print('=== Exercise 1: Temperature ===')
    room = Temperature(22.0)
    print(f'Raumtemperatur: {room.celsius}°C = {room.fahrenheit:.1f}°F')

    room.celsius = 100.0
    print(f'Kochendes Wasser: {room.celsius}°C = {room.fahrenheit:.1f}°F')

    room.celsius = -300.0
    print(f'Nach ungültigem Wert: {room.celsius}°C')

    print('\n=== Exercise 2: UserAccount ===')
    user = UserAccount('Akmed', 'Geheim123')
    print(f'User: {user.username} | Passwort: {user.masked_password}')

    user.password = '1234'
    user.password = 'SuperSicher2026'
    print(f'User: {user.username} | Neues Passwort: {user.masked_password}')


if __name__ == '__main__':
    main()
 
