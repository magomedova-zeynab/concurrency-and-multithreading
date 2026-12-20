import asyncio
import random
import time


async def fetch_data(source_id, semaphore):
    async with semaphore:
        print(f"Источник {source_id}: отправка запроса")

        await asyncio.sleep(random.randint(1, 5))

        if random.random() < 0.3:
            raise Exception(f"Ошибка при получении данных из источника {source_id}")

        return source_id, f"Данные источника {source_id}"


async def main():
    semaphore = asyncio.Semaphore(4)

    start_time = time.perf_counter()

    tasks = [
        fetch_data(i, semaphore)
        for i in range(1, 11)
    ]

    results = await asyncio.gather(
        *tasks,
        return_exceptions=True
    )

    successful_results = []
    failed_sources = []

    for i, result in enumerate(results, start=1):
        if isinstance(result, Exception):
            failed_sources.append(i)
        else:
            successful_results.append(result)

    print("\nУспешно полученные данные:")
    for source_id, data in successful_results:
        print(f"Источник {source_id}: {data}")

    print("\nИсточники с ошибками:")
    if failed_sources:
        for source_id in failed_sources:
            print(f"Источник {source_id}")
    else:
        print("Ошибок нет")

    total_time = time.perf_counter() - start_time

    print(f"\nОбщее время выполнения: {total_time:.2f} секунд")


if __name__ == "__main__":
    asyncio.run(main())