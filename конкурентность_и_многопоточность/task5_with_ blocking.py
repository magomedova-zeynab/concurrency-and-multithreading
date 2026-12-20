import threading
import time

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
        self.successful = 0
        self.rejected = 0
        self.lock = threading.Lock()

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                time.sleep(0.001)

                self.balance -= amount
                self.successful += 1

                print(f"Снятие {amount} руб. успешно. Остаток: {self.balance}")
            else:
                self.rejected += 1
                print(f"Отказ в снятии {amount} руб. Недостаточно средств.")


account = BankAccount(10000)
threads = []

for i in range(20):
    thread = threading.Thread(target=account.withdraw, args=(1000,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("\nРезультаты:")
print("Начальный баланс: 10000 руб.")
print("Успешных операций:", account.successful)
print("Отклонённых операций:", account.rejected)
print("Итоговый баланс:", account.balance)