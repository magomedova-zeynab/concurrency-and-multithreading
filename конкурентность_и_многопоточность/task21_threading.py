import time
import threading


def task(task_id, start_time, results, lock):
    start = time.perf_counter() - start_time
    print(f"Задача {task_id}: начало выполнения")

    time.sleep(2)

    end = time.perf_counter() - start_time
    print(f"Задача {task_id}: завершение выполнения")

    with lock:
        results.append((task_id, start, end))


def main():
    results = []
    threads = []
    lock = threading.Lock()

    start_time = time.perf_counter()

    for i in range(1, 11):
        thread = threading.Thread(
            target=task,
            args=(i, start_time, results, lock)
        )
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    total_time = time.perf_counter() - start_time

    results.sort(key=lambda x: x[0])

    print("\nРезультаты:")
    for task_id, start, end in results:
        print(f"Задача {task_id}: {start:.2f} - {end:.2f} сек.")

    print("\nВременная диаграмма:")
    for task_id, start, end in results:
        print(
            f"Задача {task_id}: "
            + " " * int(start * 2)
            + "|"
            + "=" * max(1, int((end - start) * 2))
            + "|"
        )

    print(f"\nОбщее время: {total_time:.2f} секунд")


if __name__ == "__main__":
    main()