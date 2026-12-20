import asyncio
import random
import time


async def process_order(order_id, start_time, events):
    start = time.perf_counter() - start_time

    print(f"Заказ {order_id}: начало обработки")

    events.append((order_id, "start", start))

    processing_time = random.randint(1, 4)

    await asyncio.sleep(processing_time)

    end = time.perf_counter() - start_time

    print(f"Заказ {order_id}: завершён за {processing_time} сек.")

    events.append((order_id, "end", end))

    return order_id, "Обработан успешно"


async def sequential_processing():
    print("\nПоследовательная обработка заказов")

    events = []
    results = []

    start_time = time.perf_counter()

    for order_id in range(1, 11):
        result = await process_order(order_id, start_time, events)
        results.append(result)

    total_time = time.perf_counter() - start_time

    print("\nРезультаты заказов:")
    for result in results:
        print(f"Заказ {result[0]}: {result[1]}")

    print("\nПорядок событий:")
    for order_id, event, moment in events:
        print(f"{moment:.2f} сек. — Заказ {order_id}: {event}")

    print(f"\nОбщее время: {total_time:.2f} секунд")


async def concurrent_processing():
    print("\nКонкурентная обработка заказов")

    events = []

    start_time = time.perf_counter()

    results = await asyncio.gather(
        *[
            process_order(order_id, start_time, events)
            for order_id in range(1, 11)
        ]
    )

    total_time = time.perf_counter() - start_time

    print("\nРезультаты заказов:")
    for result in results:
        print(f"Заказ {result[0]}: {result[1]}")

    print("\nПорядок событий:")
    for order_id, event, moment in events:
        print(f"{moment:.2f} сек. — Заказ {order_id}: {event}")

    print(f"\nОбщее время: {total_time:.2f} секунд")


async def main():
    await sequential_processing()
    print("\n" + "=" * 40)
    await concurrent_processing()


if __name__ == "__main__":
    asyncio.run(main())