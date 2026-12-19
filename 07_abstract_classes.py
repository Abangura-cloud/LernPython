from abc import ABC, abstractmethod
import math


class Shape(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def describe(self) -> None:
        print(f'{self.name} -> Fläche: {self.area():.2f}, Umfang: {self.perimeter():.2f}')


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        super().__init__(f'Kreis (r={radius})')
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius * self.radius

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float) -> None:
        super().__init__(f'Dreieck ({a}, {b}, {c})')
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self) -> float:
        return self.a + self.b + self.c

    def area(self) -> float:
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))


def main() -> None:
    shapes: list[Shape] = [
        Circle(5.0),
        Triangle(3.0, 4.0, 5.0),
    ]

    for shape in shapes:
        shape.describe()


if __name__ == '__main__':
    main()
 
