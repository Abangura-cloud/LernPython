# === Exercise 1: Vehicle -> ElectricCar ===
class Vehicle:
    def __init__(self, brand: str, speed: int = 0) -> None:
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount: int) -> None:
        self.speed += amount
        print(f'{self.brand} beschleunigt auf {self.speed} km/h')

    def info(self) -> None:
        print(f'Fahrzeug: {self.brand} | Geschwindigkeit: {self.speed} km/h')


class ElectricCar(Vehicle):
    def __init__(self, brand: str, battery_level: int, speed: int = 0) -> None:
        super().__init__(brand, speed)
        self.battery_level = battery_level

    def charge(self) -> None:
        self.battery_level = 100
        print(f'{self.brand} wurde auf 100% geladen!')

    def info(self) -> None:
        super().info()
        print(f'  -> Akkustand: {self.battery_level}%')


# === Exercise 2: Employee -> Developer & Manager ===
class Employee:
    def __init__(self, name: str, base_salary: float) -> None:
        self.name = name
        self.base_salary = base_salary

    def calculate_bonus(self) -> float:
        return self.base_salary * 0.05


class Developer(Employee):
    def __init__(self, name: str, base_salary: float, primary_language: str) -> None:
        super().__init__(name, base_salary)
        self.primary_language = primary_language

    def calculate_bonus(self) -> float:
        return self.base_salary * 0.12


class Manager(Employee):
    def __init__(self, name: str, base_salary: float, team_size: int) -> None:
        super().__init__(name, base_salary)
        self.team_size = team_size

    def calculate_bonus(self) -> float:
        return (self.base_salary * 0.15) + (self.team_size * 100)


def main() -> None:
    print('=== Exercise 1: ElectricCar ===')
    tesla = ElectricCar('Tesla Model 3', 65)
    tesla.info()
    tesla.accelerate(50)
    tesla.charge()
    tesla.info()

    print('\n=== Exercise 2: Team Bonuses (Polymorphism) ===')
    team: list[Employee] = [
        Developer('Akmed', 4500.0, 'Dart & Python'),
        Manager('Sarah', 5500.0, 6),
    ]

    for member in team:
        print(f'{member.name}: Bonus = {member.calculate_bonus():.2f}€')


if __name__ == '__main__':
    main()

