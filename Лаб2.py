
# # Импорт библиотеки для математических вычислений
import numpy as np

# # Устанавливаем начальное значение для генератора случайных чисел, чтобы результаты были воспроизводимыми
# #np.random.seed(42)
#
# # Генерируем 10 точек со случайными координатами (нормальное распределение)
# points = np.random.randn(10, 2)
#
# # Нормализуем точки - делаем их длину равной 1 (помещаем на единичную окружность)
# points = points / np.linalg.norm(points, axis=1, keepdims=True)
#
# # Функция для преобразования координат точки в угол
# def point2angle(x):
#     """Преобразует точку в угол от 0 до 2π"""
#     # arctan2(y, x) вычисляет угол между осью X и вектором (x,y)
#     angle = np.arctan2(x[1], x[0])
#     # Если угол отрицательный, добавляем 2π чтобы получить диапазон [0, 2π]
#     return angle if angle >= 0 else angle + 2 * np.pi
#
# # 1. Создаем массив углов для всех точек
# angles = np.array([point2angle(point) for point in points])
# # Выводим углы, округленные до 3 знаков после запятой
# print("Углы точек:", np.round(angles, 3))
#
# # 2. Находим индекс точки с наименьшим углом
# min_idx = np.argmin(angles)
# # Выводим эту точку и ее угол
# print(f"\nТочка с наименьшим углом: {points[min_idx]} (угол: {angles[min_idx]:.3f})")
#
# # 3. Сортируем точки по возрастанию углов
# # Получаем индексы, которые отсортируют массив angles по возрастанию
# sorted_indices = np.argsort(angles)
# # Применяем эти индексы к массиву точек
# sorted_points = points[sorted_indices]
# print("\nОтсортированные точки:")
# # Выводим отсортированные точки с их углами
# for i, point in enumerate(sorted_points):
#     print(f"{i+1}. {point} -> {angles[sorted_indices[i]]:.3f}")
#
# # 4. Фильтруем точки, оставляя только те, чьи углы между 0 и π/2
# # Создаем маску (булев массив) где True для углов в нужном диапазоне
# mask = (angles >= 0) & (angles <= np.pi/2)
# # Применяем маску к точкам и углам
# filtered_points = points[mask]
# filtered_angles = angles[mask]
# # Выводим отфильтрованные углы
# print(f"\nУглы от 0 до π/2: {np.round(filtered_angles, 3)}")
#

#2
# Создаем стандартные матрицы
# A = np.eye(3)  # единичная матрица 3x3
# B = np.full((3, 2), 2)  # матрица 3x2 из двоек
# C = np.arange(1, 7).reshape(2, 3)  # матрица 2x3 с числами 1-6
# D = np.random.randint(1, 10, (2, 2))  # случайная матрица 2x2
#
# print("Блоки матрицы:")
# print("A =\n", A)
# print("B =\n", B)
# print("C =\n", C)
# print("D =\n", D)
#
# # Строим блочную матрицу
# # [[A, B],
# #  [C, D]]
# block_matrix = np.block([[A, B],
#                         [C, D]])
#
# print("\nБлочная матрица:")
# print(block_matrix)
#
# # Применяем функции обработки данных
# print(f"\nСумма всех элементов: {np.sum(block_matrix)}")
# print(f"Среднее значение: {np.mean(block_matrix):.2f}")
# print(f"Максимальный элемент: {np.max(block_matrix)}")
# print(f"Минимальный элемент: {np.min(block_matrix)}")
# print(f"След матрицы: {np.trace(block_matrix)}")
#
# # Поэлементные операции
# squared_matrix = np.square(block_matrix)  # квадраты элементов
# sqrt_matrix = np.sqrt(np.abs(block_matrix))  # корни из модулей
#
# print(f"\nСумма квадратов элементов: {np.sum(squared_matrix)}")
# print(f"Произведение всех элементов: {np.prod(block_matrix)}")

#3

# def is_positive_definite(matrix):
#     """Перевіряє чи матриця додатно визначена за критерієм Сильвестра"""
#     n = matrix.shape[0]
#
#     for i in range(1, n + 1):
#         minor = matrix[:i, :i]  # головний мінор i-го порядку
#         if np.linalg.det(minor) <= 0:
#             return False
#     return True
# # Матриці з умови
# A = np.array([[22, -9, 7],
#               [-9, 22, -19],
#               [7, -19, 17]])
#
# B = np.array([[9, 9, 2, 5, 5],
#               [-4, 1, 1, 2, 8],
#               [8, 7, 0, 4, 2],
#               [4, -1, 9, 7, -5],
#               [2, 5, 2, -4, 8]])
#
# # Перевірка
# print("A додатно визначена:", is_positive_definite(A))
# print("B додатно визначена:", is_positive_definite(B))

#4

# # Генеруємо 10 точок
points = np.random.rand(5, 2)
print(points)
#
# # Матриця манхеттенських відстаней
#dist = np.abs(points[:, None] - points).sum(axis=2)
#print(np.abs(points[:, None] - points).sum(axis=2))

#
# # Знаходимо найвіддаленіші точки
# i, j = np.unravel_index(np.argmax(dist), dist.shape)
#
# print("Найвіддаленіші точки:")
# print(f"Точка {i+1}: {points[i]}")
# print(f"Точка {j+1}: {points[j]}")
# print(f"Відстань: {dist[i,j]:.3f}")


#5

# def replace_max_with_mean():
#     # Зчитуємо вектор з файлу
#     data = np.loadtxt('input.csv', delimiter=',')
#
#     # Замінюємо максимальний елемент на середнє значення
#     data[data.argmax()] = data.mean()
#
#     # Записуємо результат у файл
#     np.savetxt('output.csv', data, delimiter=',', fmt='%.6f')
#
# # Викликаємо функцію
# replace_max_with_mean()


