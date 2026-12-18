class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            print(f'Eingezahlt: +{amount:.2f}€ | Neuer Kontostand: {self.balance:.2f}€')
        else:
            print(f'Ungültiger Betrag! Kontostand bleibt: {self.balance:.2f}€')

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print('Ungültiger Betrag!')
        elif amount <= self.balance:
            self.balance -= amount
            print(f'Abgehoben: -{amount:.2f}€ | Neuer Kontostand: {self.balance:.2f}€')
        else:
            print(f'Nicht genug Guthaben für {amount:.2f}€! (Verfügbar: {self.balance:.2f}€)')

    def print_statement(self) -> None:
        print(f'Inhaber: {self.owner} | Aktueller Kontostand: {self.balance:.2f}€')


def main() -> None:
    account = BankAccount('Akmed Bangura', 100.0)
    account.print_statement()
    account.deposit(50.0)
    account.withdraw(30.0)
    account.withdraw(200.0)
    account.print_statement()


if __name__ == '__main__':
    main()

