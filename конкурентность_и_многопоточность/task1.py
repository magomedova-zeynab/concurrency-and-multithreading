import time
import threading


def task_a(results, events, start_time):
    start = time.perf_counter() - start_time
    events.append((start, "task_a", "START"))
    print("task_a: начало выполнения")

    time.sleep(3)

    end = time.perf_counter() - start_time
    events.append((end, "task_a", "END"))
    print("task_a: завершение выполнения")

    results["task_a"] = (start, end)


def task_b(results, events, start_time):
    start = time.perf_counter() - start_time
    events.append((start, "task_b", "START"))
    print("task_b: начало выполнения")

    time.sleep(5)

    end = time.perf_counter() - start_time
    events.append((end, "task_b", "END"))
    print("task_b: завершение выполнения")

    results["task_b"] = (start, end)


def print_results(title, results, events, total_time):
    print(f"\n{title}:\n")

    print("Время | task_a | task_b")
    print("-----------------------")

    # Объединяем события с одинаковым временем отображения
    grouped_events = {}

    for moment, task, action in events:
        moment = round(moment, 1)
        if moment not in grouped_events:
            grouped_events[moment] = {"task_a": "", "task_b": ""}
        grouped_events[moment][task] = action

    for moment in sorted(grouped_events):
        a = grouped_events[moment]["task_a"]
        b = grouped_events[moment]["task_b"]
        print(f"{moment:4.1f} | {a:<6} | {b:<6}")

    print("\nДиаграмма:")

    scale = 5

    for name, (start, end) in results.items():
        spaces = " " * int(start * scale)
        bar = "=" * int((end - start) * scale)

        print(
            f"{name}: {spaces}[{bar}] "
            f"{start:.1f} - {end:.1f}"
        )

    print(f"\nОбщее время: {total_time:.2f} сек.")


# 1. Последовательное выполнение

def sequential_execution():
    results = {}
    events = []

    start_time = time.perf_counter()

    task_a(results, events, start_time)
    task_b(results, events, start_time)

    total_time = time.perf_counter() - start_time

    print_results(
        "Последовательное выполнение",
        results, events, total_time
    )


# 2. Конкурентное выполнение

def concurrent_execution():
    results = {}
    events = []

    start_time = time.perf_counter()

    thread_a = threading.Thread(
        target=task_a,
        args=(results, events, start_time)
    )

    thread_b = threading.Thread(
        target=task_b,
        args=(results, events, start_time)
    )

    thread_a.start()
    thread_b.start()

    thread_a.join()
    thread_b.join()

    total_time = time.perf_counter() - start_time

    print_results(
        "Конкурентное выполнение",
        results, events, total_time
    )


if __name__ == "__main__":
    sequential_execution()
    concurrent_execution()