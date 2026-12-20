import threading
import time


class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.log = []

    def deposit(self, amount):
        current = self.balance
        time.sleep(0.001)

        self.balance = current + amount
        self.log.append(("Пополнение", amount))

        print(f"Пополнение: +{amount} руб.")

    def withdraw(self, amount):
        current = self.balance

        if current >= amount:
            time.sleep(0.001)

            self.balance = current - amount
            self.log.append(("Снятие", amount))

            print(f"Снятие: -{amount} руб.")
        else:
            print(f"Отказ в снятии {amount} руб.")


account = BankAccount(10000)
threads = []

for i in range(5):
    thread = threading.Thread(target=account.deposit, args=(500,))
    threads.append(thread)

for i in range(10):
    thread = threading.Thread(target=account.withdraw, args=(700,))
    threads.append(thread)

for i in range(5):
    thread = threading.Thread(target=account.withdraw, args=(300,))
    threads.append(thread)

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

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
print("Журнал соответствует балансу:",
      expected_balance == account.balance)
#Без блокировки результат может отличаться от ожидаемого из-за одновременного изменения баланса несколькими потоками.