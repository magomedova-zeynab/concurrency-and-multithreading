import time
import threading
from concurrent.futures import ThreadPoolExecutor

active_downloads = 0
max_active_downloads = 0
lock = threading.Lock()


def download_file(file_number):
    global active_downloads, max_active_downloads

    filename = f"file_{file_number}.txt"

    duration = 1 + (file_number % 3)

    with lock:
        active_downloads += 1

        if active_downloads > max_active_downloads:
            max_active_downloads = active_downloads

    print(f"Начало загрузки {filename}")

    start = time.perf_counter()
    time.sleep(duration)
    download_time = time.perf_counter() - start

    print(f"Завершение загрузки {filename}")

    with lock:
        active_downloads -= 1

    return filename, download_time


def reset_counter():
    global active_downloads, max_active_downloads

    with lock:
        active_downloads = 0
        max_active_downloads = 0


def print_results(results, total_time):
    print("\nРезультаты загрузки:")

    for filename, download_time in results:
        print(f"{filename}: {download_time:.2f} сек.")

    print(f"\nМаксимальное количество одновременных загрузок: "
          f"{max_active_downloads}")

    print(f"Общее время выполнения: {total_time:.2f} сек.")



def sequential_download():
    print("\n========== ПОСЛЕДОВАТЕЛЬНАЯ ЗАГРУЗКА ==========")

    reset_counter()
    results = []

    start = time.perf_counter()

    for i in range(1, 11):
        results.append(download_file(i))

    total_time = time.perf_counter() - start

    print_results(results, total_time)



def threading_download():
    print("\n========== THREADING.THREAD ==========")

    reset_counter()
    results = []
    results_lock = threading.Lock()

    def worker(i):
        result = download_file(i)

        with results_lock:
            results.append(result)

    threads = []

    start = time.perf_counter()

    for i in range(1, 11):
        thread = threading.Thread(target=worker, args=(i,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    total_time = time.perf_counter() - start

    results.sort()

    print_results(results, total_time)



def pool_download():
    print("\n========== THREAD POOL EXECUTOR ==========")

    reset_counter()

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(download_file, range(1, 11)))

    total_time = time.perf_counter() - start

    print_results(results, total_time)



if __name__ == "__main__":
    sequential_download()
    threading_download()
    pool_download()