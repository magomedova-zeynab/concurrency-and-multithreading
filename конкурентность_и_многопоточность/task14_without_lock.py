import multiprocessing
import time


def withdraw(balance, results):
    successful = 0
    rejected = 0

    for i in range(100):
        if balance.value >= 100:
            time.sleep(0.0001)
            balance.value -= 100
            successful += 1
        else:
            rejected += 1

    results.put((successful, rejected))


if __name__ == "__main__":
    balance = multiprocessing.Value('i', 100000, lock=False)
    results = multiprocessing.Queue()

    processes = []

    for i in range(10):
        process = multiprocessing.Process(
            target=withdraw,
            args=(balance, results)
        )
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    total_successful = 0
    total_rejected = 0

    for i in range(10):
        successful, rejected = results.get()
        total_successful += successful
        total_rejected += rejected

    results.close()

    expected_balance = 100000 - total_successful * 100

    print("Результаты работы без блокировки:")
    print("Успешные операции:", total_successful)
    print("Отклонённые операции:", total_rejected)
    print("Итоговый баланс:", balance.value)
    print("Ожидаемый баланс:", expected_balance)
    print("Баланс корректен:", balance.value == expected_balance)