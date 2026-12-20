import asyncio


async def worker(number):
    try:
        print(f"Задача {number}: выполняется")

        await asyncio.sleep(10)

        print(f"Задача {number}: завершена")

    except asyncio.CancelledError:
        print(f"Задача {number}: отменена")
        raise


async def main():
    tasks = []

    for i in range(1, 6):
        task = asyncio.create_task(worker(i))
        tasks.append(task)
        print(f"Задача {i}: создана")

    await asyncio.sleep(3)

    print("\nОтмена двух задач")

    tasks[1].cancel()
    tasks[3].cancel()

    await asyncio.gather(*tasks, return_exceptions=True)

    print("\nСостояние задач:")

    for i, task in enumerate(tasks, start=1):
        if task.cancelled():
            status = "отменена"
        elif task.done():
            status = "завершена"
        else:
            status = "выполняется"

        print(f"Задача {i}: {status}")


if __name__ == "__main__":
    asyncio.run(main())