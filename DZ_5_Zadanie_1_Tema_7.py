import threading
import time

def calculate_squares():
  """Вычисляет квадраты чисел от 1 до 10"""
  for i in range(1, 11):
      result = i ** 2
      print(f"Квадрат числа {i} = {result}")
      time.sleep(0.1)

  def calculate_cubes():
    """Вычисляет кубы чисел от 1 до 10"""
    for i in range(1, 11):
        result = i ** 3
        print(f"Куб числа {i} = {result}")
        time.sleep(0.1)

print("Запуск потоков для вычисления квадратов и кубов")

thread1 = threading.Thread(target=calculate_squares)
thread2 = threading.Thread(target=calculate_squares)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Оба потока завершили работу")