class Person:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


class Colors:
    BLUE = 'blue'
    RED = 'red'


class Button:
    # `*` enforces keyword-only arguments after `text`, matching Dart's `{required color, width = 120}`
    def __init__(self, text: str, *, color: str, width: int = 120) -> None:
        self.text = text
        self.color = color
        self.width = width


class Rectangle:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def calculate_perimeter(self) -> float:
        return 2 * (self.x + self.y)

    def calculate_area(self) -> float:
        return self.x * self.y

    def scale(self, factor: float) -> None:
        self.x *= factor
        self.y *= factor


class Author:
    def __init__(self, name: str, birth_year: int) -> None:
        self.name = name
        self.birth_year = birth_year


class Book:
    def __init__(self, title: str, pages: int, author: Author) -> None:
        self.title = title
        self.pages = pages
        self.author = author


def main() -> None:
    # --- Aufgabe 1 ---
    print('=== Aufgabe 1 ===')
    student = Person('Lisa', 21)
    print(f'{student.name} ist {student.age} Jahre alt')

    # --- Aufgabe 2 ---
    print('\n=== Aufgabe 2 ===')
    submit_button = Button('Absenden', color=Colors.BLUE, width=120)
    cancel_button = Button('Abbrechen', color=Colors.RED)

    print(f'Button: {submit_button.text}')
    print(f'Farbe: {submit_button.color}')
    print(f'Breite: {submit_button.width}')
    print(f'Zweiter Button: {cancel_button.text}, Farbe: {cancel_button.color}, Breite: {cancel_button.width}')

    # --- Aufgabe 3 (Subtask 1 & 2) ---
    print('\n=== Aufgabe 3: Subtask 1 & 2 ===')
    rect = Rectangle(5, 3)
    print(f'Ursprüngliche Fläche: {rect.calculate_area()}')
    print(f'Ursprünglicher Umfang: {rect.calculate_perimeter()}')

    rect.x = 7
    print(f'Neue Fläche: {rect.calculate_area()}')
    print(f'Neuer Umfang: {rect.calculate_perimeter()}')

    # --- Aufgabe 3 (Subtask 3: Scale) ---
    print('\n=== Aufgabe 3: Subtask 3 (Scale) ===')
    scaled_rect = Rectangle(10, 4)
    print(f'Start -> Fläche: {scaled_rect.calculate_area()}, Umfang: {scaled_rect.calculate_perimeter()}')

    scaled_rect.scale(0.5)
    print(f'Nach Faktor 0.5 -> Fläche: {scaled_rect.calculate_area()}, Umfang: {scaled_rect.calculate_perimeter()}')

    scaled_rect.scale(2)
    print(f'Nach Faktor 2 -> Fläche: {scaled_rect.calculate_area()}, Umfang: {scaled_rect.calculate_perimeter()}')

    # --- Aufgabe 4 ---
    print('\n=== Aufgabe 4 ===')
    kafka = Author('Franz Kafka', 1883)
    process = Book('Der Prozess', 280, kafka)

    print(f'Buch: "{process.title}"')
    print(f'Seiten: {process.pages}')
    print(f'Autor: {process.author.name}')


if __name__ == '__main__':
    main()
 
