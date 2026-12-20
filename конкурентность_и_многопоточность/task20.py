import asyncio
import time


async def worker_a_blocking():
    print("Worker A: начало выполнения")
    time.sleep(3)
    print("Worker A: завершение выполнения")


async def worker_b_blocking():
    print("Worker B: начало выполнения")
    time.sleep(3)
    print("Worker B: завершение выполнения")


async def worker_a_async():
    print("Worker A: начало выполнения")
    await asyncio.sleep(3)
    print("Worker A: завершение выполнения")


async def worker_b_async():
    print("Worker B: начало выполнения")
    await asyncio.sleep(3)
    print("Worker B: завершение выполнения")


async def experiment_blocking():
    print("\nЭксперимент 1: time.sleep()")

    start_time = time.perf_counter()

    await asyncio.gather(
        worker_a_blocking(),
        worker_b_blocking()
    )

    total_time = time.perf_counter() - start_time

    print(f"Общее время: {total_time:.2f} секунд")


async def experiment_async():
    print("\nЭксперимент 2: asyncio.sleep()")

    start_time = time.perf_counter()

    await asyncio.gather(
        worker_a_async(),
        worker_b_async()
    )

    total_time = time.perf_counter() - start_time

    print(f"Общее время: {total_time:.2f} секунд")


async def main():
    await experiment_blocking()
    await experiment_async()


if __name__ == "__main__":
    asyncio.run(main())