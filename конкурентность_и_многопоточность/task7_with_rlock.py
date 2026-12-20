import threading


class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.RLock()

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                self.balance -= amount
                print(f"Снято {amount} руб.")
                return True
            else:
                print("Недостаточно средств.")
                return False

    def withdraw_with_report(self, amount):
        with self.lock:
            print("\nВыполнение операции:")

            result = self.withdraw(amount)
            balance = self.get_balance()

            if result:
                print("Снятие выполнено успешно.")
            else:
                print("Снятие отклонено.")

            print("Текущий баланс:", balance, "руб.")


account = BankAccount(10000)

account.withdraw_with_report(3000)
account.withdraw_with_report(8000)