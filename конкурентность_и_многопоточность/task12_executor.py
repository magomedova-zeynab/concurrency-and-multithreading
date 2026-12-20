import time
from concurrent.futures import ProcessPoolExecutor


def simulate_infection(initial_infected, population, rate):
    infected = initial_infected

    for i in range(1000):
        new_infected = rate * infected * (1 - infected / population)
        infected += new_infected

    return infected


def parallel_simulation(settlements):
    with ProcessPoolExecutor() as executor:
        futures = [
            executor.submit(
                simulate_infection,
                initial_infected,
                population,
                rate
            )
            for initial_infected, population, rate in settlements
        ]

        results = [future.result() for future in futures]

    return results


if __name__ == "__main__":
    settlements = [
        (10, 1000, 0.2),
        (20, 2000, 0.15),
        (50, 5000, 0.1),
        (5, 800, 0.25),
        (30, 3000, 0.18)
    ]

    start_time = time.perf_counter()

    results = parallel_simulation(settlements)

    end_time = time.perf_counter()

    print("Параллельное моделирование:")
    for i, result in enumerate(results):
        print(f"Населённый пункт {i + 1}: {result:.2f}")

    print(f"Время выполнения: {end_time - start_time:.6f} секунд")