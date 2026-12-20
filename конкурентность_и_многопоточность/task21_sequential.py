import time


def task(task_id, start_time, results):
    start = time.perf_counter() - start_time
    print(f"Задача {task_id}: начало выполнения")

    time.sleep(2)

    end = time.perf_counter() - start_time
    print(f"Задача {task_id}: завершение выполнения")

    results.append((task_id, start, end))


def main():
    results = []
    start_time = time.perf_counter()

    for i in range(1, 11):
        task(i, start_time, results)

    total_time = time.perf_counter() - start_time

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