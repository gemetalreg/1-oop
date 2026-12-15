class BankAccount:
    # Атрибут класса для подсчёта созданных счетов
    _accounts_created = 0

    def __init__(self, owner: str, account_number: str | int, balance: float = 0):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным.")
        
        self.owner = owner
        self.account_number = account_number
        self.balance = balance
        
        # Увеличиваем счётчик при создании каждого нового экземпляра
        BankAccount._accounts_created += 1

    def deposit(self, amount: float) -> None:
        """Пополнение счёта на сумму amount."""
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть больше нуля.")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        """Снятие денег со счёта."""
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть больше нуля.")
        if amount > self.balance:
            raise ValueError("Недостаточно средств на счёте.")
        self.balance -= amount

    def transfer_to(self, other_account: "BankAccount", amount: float) -> None:
        """Перевод денег на другой счёт BankAccount."""
        if not isinstance(other_account, BankAccount):
            raise TypeError("Получатель должен быть объектом класса BankAccount.")
        
        # Используем уже написанные методы, чтобы не дублировать проверки
        self.withdraw(amount)
        other_account.deposit(amount)

    def info(self) -> str:
        """Возвращает строку с краткой информацией о счёте."""
        return f"Счёт №{self.account_number} | Владелец: {self.owner} | Баланс: {self.balance:.2f}"

    @classmethod
    def get_accounts_created(cls) -> int:
        """Возвращает количество созданных счетов."""
        return cls._accounts_created
