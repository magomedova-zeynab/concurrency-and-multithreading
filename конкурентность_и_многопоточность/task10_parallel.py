import multiprocessing
import random
import time


def process_chunk(data):
    minimum = min(data)
    maximum = max(data)
    total = sum(data)

    return minimum, maximum, total


def process_worker(data, result_queue):
    result_queue.put(process_chunk(data))


if __name__ == "__main__":
    random.seed(42)

    print("Создание массива...")
    data = [random.randint(1, 100000) for i in range(10_000_000)]

    chunk_size = len(data) // 4
    chunks = []

    for i in range(4):
        start = i * chunk_size
        end = (i + 1) * chunk_size if i < 3 else len(data)
        chunks.append(data[start:end])

    result_queue = multiprocessing.Queue()
    processes = []

    start_time = time.perf_counter()

    for chunk in chunks:
        process = multiprocessing.Process(
            target=process_worker,
            args=(chunk, result_queue)
        )
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    results = []

    for i in range(4):
        results.append(result_queue.get())

    end_time = time.perf_counter()

    minimum = min(result[0] for result in results)
    maximum = max(result[1] for result in results)
    total = sum(result[2] for result in results)

    print("\nРезультаты параллельной обработки:")
    print("Минимум:", minimum)
    print("Максимум:", maximum)
    print("Сумма:", total)
    print("Время выполнения:",
          round(end_time - start_time, 3), "сек.")

    result_queue.close()
