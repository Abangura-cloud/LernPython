class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        return self.width == self.height

    def print_info(self, label: str) -> None:
        print(
            f'{label} ({self.width} x {self.height}) -> '
            f'Fläche: {self.area()}, Umfang: {self.perimeter()}, Quadrat: {self.is_square()}'
        )


def main() -> None:
    r1 = Rectangle(5.0, 10.0)
    r2 = Rectangle(6.0, 6.0)

    r1.print_info('Rechteck 1')
    r2.print_info('Rechteck 2')


if __name__ == '__main__':
    main()
 
