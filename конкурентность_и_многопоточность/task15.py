import asyncio
import time


async def task_a(start_time, events):
    start = time.perf_counter() - start_time
    print("Task A: начало выполнения")

    events.append(("Task A", "start", start))

    await asyncio.sleep(3)

    end = time.perf_counter() - start_time
    print("Task A: завершение выполнения")

    events.append(("Task A", "end", end))


async def task_b(start_time, events):
    start = time.perf_counter() - start_time
    print("Task B: начало выполнения")

    events.append(("Task B", "start", start))

    await asyncio.sleep(5)

    end = time.perf_counter() - start_time
    print("Task B: завершение выполнения")

    events.append(("Task B", "end", end))


def print_timeline(events):
    print("\nВременная диаграмма:")

    for task in ["Task A", "Task B"]:
        start = 0
        end = 0

        for name, event, moment in events:
            if name == task:
                if event == "start":
                    start = moment
                else:
                    end = moment

        print(f"{task}: {start:.2f} - {end:.2f} сек.")
        print(" " * int(start * 2) + "|" +
              "=" * max(1, int((end - start) * 2)) + "|")


async def sequential_execution():
    events = []
    start_time = time.perf_counter()

    await task_a(start_time, events)
    await task_b(start_time, events)

    total_time = time.perf_counter() - start_time

    print("\nПоследовательное выполнение:")
    print_timeline(events)
    print(f"\nОбщее время: {total_time:.2f} секунд")


async def concurrent_execution():
    events = []
    start_time = time.perf_counter()

    await asyncio.gather(
        task_a(start_time, events),
        task_b(start_time, events)
    )

    total_time = time.perf_counter() - start_time

    print("\nКонкурентное выполнение:")
    print_timeline(events)
    print(f"\nОбщее время: {total_time:.2f} секунд")


async def main():
    await sequential_execution()

    print("\n" + "=" * 40 + "\n")

    await concurrent_execution()


if __name__ == "__main__":
    asyncio.run(main())