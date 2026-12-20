import time


def calculate(number):
    result = 0

    for i in range(1, number + 1):
        result += i * i

    return result


if __name__ == "__main__":
    # Четыре независимых вычисления.
    numbers = [500000, 600000, 700000, 800000]

    start_time = time.perf_counter()

    results = []

    for number in numbers:
        result = calculate(number)
        results.append(result)
        print(f"Сумма квадратов от 1 до {number}: {result}")

    end_time = time.perf_counter()

    print("\nОбщее время выполнения:",
          round(end_time - start_time, 3), "сек.")
