import threading
import time


class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.lock = threading.Lock()
        self.log = []

    def deposit(self, amount):
        with self.lock:
            self.balance += amount
            self.log.append(("Пополнение", amount))
            print(f"Пополнение: +{amount} руб. Баланс: {self.balance}")

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                self.balance -= amount
                self.log.append(("Снятие", amount))
                print(f"Снятие: -{amount} руб. Баланс: {self.balance}")
            else:
                print(f"Отказ в снятии {amount} руб. Недостаточно средств.")


account = BankAccount(10000)
threads = []

# 5 потоков пополнения по 500 рублей
for i in range(5):
    thread = threading.Thread(target=account.deposit, args=(500,))
    threads.append(thread)

# 10 потоков снятия по 700 рублей
for i in range(10):
    thread = threading.Thread(target=account.withdraw, args=(700,))
    threads.append(thread)

# 5 потоков снятия по 300 рублей
for i in range(5):
    thread = threading.Thread(target=account.withdraw, args=(300,))
    threads.append(thread)

# Запуск всех потоков
for thread in threads:
    thread.start()

# Ожидание завершения всех потоков
for thread in threads:
    thread.join()

# Проверка журнала
expected_balance = 10000

for operation, amount in account.log:
    if operation == "Пополнение":
        expected_balance += amount
    else:
        expected_balance -= amount

print("\nРезультаты:")
print("Количество операций:", len(account.log))
print("Баланс по журналу:", expected_balance)
print("Фактический баланс:", account.balance)
print("Баланс неотрицательный:", account.balance >= 0)
print("Журнал соответствует балансу:",
      expected_balance == account.balance)
