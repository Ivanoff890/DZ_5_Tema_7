import threading
import time

def print_numbers(thread_name):
    """Выводит числа от 1 до 10 с задержкой в 1 секунду"""
    for i in range(1, 11):
      print(f"{thread_name}: число {i}")
      time.sleep(1) # задержка в 1 сек

# Создаём и запускаем несколько потоков
print("Запуск нескольких потоков (с задержкой).")

# создаём 3 потока
threads = []
for i in range(3):
    thread = threading.Thread(target=print_numbers, args=(f"Поток-{i+1}",))
    threads.append(thread)
    thread.start()

# Ждём завершения всех потоков
for thread in threads:
    thread.join()

print("Все потоки завершили работу")
