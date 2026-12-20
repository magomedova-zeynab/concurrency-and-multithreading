import asyncio
import random
import time


async def process_order(order_id, semaphore, counter, limit):
    async with semaphore:
        counter[0] += 1

        if counter[0] > counter[1]:
            counter[1] = counter[0]

        print(
            f"Заказ {order_id}: начало обработки. "
            f"Одновременно выполняется: {counter[0]}"
        )

        processing_time = random.randint(1, 4)
        await asyncio.sleep(processing_time)

        print(f"Заказ {order_id}: завершён")

        counter[0] -= 1


async def run_experiment(limit):
    semaphore = asyncio.Semaphore(limit)
    counter = [0, 0]

    start_time = time.perf_counter()

    await asyncio.gather(
        *[
            process_order(i, semaphore, counter, limit)
            for i in range(1, 16)
        ]
    )

    total_time = time.perf_counter() - start_time

    print(f"\nОграничение: {limit}")
    print(f"Максимум одновременно выполняемых задач: {counter[1]}")
    print(f"Общее время: {total_time:.2f} секунд")

    return total_time


async def main():
    for limit in [1, 3, 5, 15]:
        print("\n" + "=" * 40)
        await run_experiment(limit)


if __name__ == "__main__":
    asyncio.run(main())