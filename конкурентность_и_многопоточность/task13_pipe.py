import multiprocessing
import random
import time


def calculate_numbers(connection):
    numbers = connection.recv()

    result = {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }

    connection.send(result)
    connection.close()


if __name__ == "__main__":
    parent_connection, child_connection = multiprocessing.Pipe()

    numbers = [random.randint(1, 100) for i in range(100)]

    print("Список чисел:")
    print(numbers)

    start_time = time.perf_counter()

    process = multiprocessing.Process(
        target=calculate_numbers,
        args=(child_connection,)
    )

    process.start()

    child_connection.close()

    parent_connection.send(numbers)

    result = parent_connection.recv()

    process.join()

    parent_connection.close()

    end_time = time.perf_counter()

    print("\nРезультаты вычислений:")
    print("Сумма:", result["sum"])
    print("Среднее:", result["average"])
    print("Минимум:", result["min"])
    print("Максимум:", result["max"])

    print(f"\nВремя выполнения: {end_time - start_time:.6f} секунд")