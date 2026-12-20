import time
from concurrent.futures import ThreadPoolExecutor


def task(task_id, start_time):
    start = time.perf_counter() - start_time
    print(f"Задача {task_id}: начало выполнения")

    time.sleep(2)

    end = time.perf_counter() - start_time
    print(f"Задача {task_id}: завершение выполнения")

    return task_id, start, end


def main():
    start_time = time.perf_counter()

    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [
            executor.submit(task, i, start_time)
            for i in range(1, 11)
        ]

        results = [future.result() for future in futures]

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