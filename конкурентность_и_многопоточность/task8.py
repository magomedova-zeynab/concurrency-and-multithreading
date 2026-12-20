import queue
import threading
import time
import random


orders = queue.Queue()


def producer(producer_id, count):
    products = ["Ноутбук", "Телефон", "Наушники", "Клавиатура", "Мышь"]

    for i in range(count):
        order = {
            "id": producer_id * 100 + i + 1,
            "product": random.choice(products),
            "quantity": random.randint(1, 5)
        }

        orders.put(order)
        print(f"Производитель {producer_id}: создан заказ {order}")


def consumer(consumer_id):
    while True:
        order = orders.get()

        if order is None:
            orders.task_done()
            print(f"Потребитель {consumer_id}: завершает работу")
            break

        print(f"Потребитель {consumer_id}: обрабатывает заказ {order['id']}")
        time.sleep(random.uniform(0.1, 0.5))
        print(
            f"Потребитель {consumer_id}: заказ {order['id']} "
            f"({order['product']}, {order['quantity']} шт.) выполнен"
        )

        orders.task_done()


if __name__ == "__main__":
    consumers = []

    for i in range(3):
        thread = threading.Thread(target=consumer, args=(i + 1,))
        consumers.append(thread)
        thread.start()

    producers = []

    for i in range(2):
        thread = threading.Thread(target=producer, args=(i + 1, 5))
        producers.append(thread)
        thread.start()

    for thread in producers:
        thread.join()

    # Отправляем каждому потребителю сигнал о завершении работы.
    for i in range(3):
        orders.put(None)

    # Ждём обработки всех заказов и сигналов завершения.
    orders.join()

    for thread in consumers:
        thread.join()

    print("\nВсе заказы обработаны.")
