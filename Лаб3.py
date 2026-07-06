#1
# import numpy as np
# import matplotlib.pyplot as plt
#
# # Создаем данные
# x1 = np.linspace(-np.pi, np.pi, 1000)
# f = np.sin(x1**2)
# g = np.cos(x1**2)
#
# x2 = np.linspace(-2, 2, 500)
# u = x2 / 20
# v = np.exp(x2)
#
# # Способ 1
# plt.figure(figsize=(10, 6))
#
# plt.subplot(2, 1, 1)
# plt.plot(x1, f, 'r-', label='sin(x²)')
# plt.plot(x1, g, 'b--', label='cos(x²)')
# plt.title('sin(x²) и cos(x²)')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid(True)
#
# plt.subplot(2, 1, 2)
# plt.plot(x2, u, 'g-', label='x/20')
# plt.plot(x2, v, 'm-', label='e^x')
# plt.title('x/20 и e^x')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid(True)
#
# plt.tight_layout()
# plt.show()
#
# # Способ 2
# plt.figure(figsize=(12, 8))
#
# plt.subplot(2, 2, 1)
# plt.plot(x1, f, 'r-')
# plt.title('sin(x²)')
# plt.grid(True)
#
# plt.subplot(2, 2, 2)
# plt.plot(x1, g, 'b-')
# plt.title('cos(x²)')
# plt.grid(True)
#
# plt.subplot(2, 2, 3)
# plt.plot(x2, u, 'g-')
# plt.title('x/20')
# plt.grid(True)
#
# plt.subplot(2, 2, 4)
# plt.plot(x2, v, 'm-')
# plt.title('e^x')
# plt.grid(True)
#
# plt.tight_layout()
# plt.show()

#2
# import numpy as np
# import matplotlib.pyplot as plt
#
# plt.figure()
# phi = np.linspace(0, 8*np.pi, 1000)
# rho = 2 * phi
#
# ax = plt.subplot(111, projection='polar')
# ax.plot(phi, rho, 'g*-', linewidth=1, markersize=3, markevery=50)
# plt.title(r'Полярная система: $\rho = 2\varphi$', pad=20)
# plt.grid(True)
# plt.tight_layout()
# plt.show()

#3
# import numpy as np
# import matplotlib.pyplot as plt
# plt.figure()
# # Первый отрезок: sqrt(x) для x ∈ [0, 1]
# x1 = np.linspace(0, 1, 100)
# y1 = np.sqrt(x1)
# plt.plot(x1, y1, 'r-', linewidth=2, label=r'$\sqrt{x}$')
# # Второй отрезок: y = 1 для x ∈ (1, 3]
# x2 = np.linspace(1, 3, 50)
# y2 = np.ones_like(x2)
# plt.plot(x2, y2, 'b--', linewidth=2, label='1')
# # Третий отрезок: (x-4)² для x ∈ (3, 5]
# x3 = np.linspace(3, 5, 100)
# y3 = (x3 - 4)**2
# plt.plot(x3, y3, 'g-.', linewidth=2, label=r'$(x-4)^2$')
# plt.title('Кусочно-заданная функция')
# plt.xlabel('x')
# plt.ylabel('f(x)')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.xlim(0, 5)
# plt.ylim(0, 2)
# plt.tight_layout()
# plt.show()

# 4

# import numpy as np
# import matplotlib.pyplot as plt
#
# plt.figure()
# t = np.linspace(0, 2*np.pi, 1000)
# x = 2*np.sin(t) - (2/3)*np.sin(2*t)
# y = 2*np.cos(t) - (2/3)*np.cos(2*t)
#
# plt.plot(x, y, 'purple', linewidth=2)
# plt.title('Параметрически заданная функция')
# plt.xlabel('x(t)')
# plt.ylabel('y(t)')
# plt.grid(True, alpha=0.3)
# plt.axis('equal')
# plt.tight_layout()
# plt.show()

#5
# import numpy as np
# import matplotlib.pyplot as plt
# plt.figure()
# x = np.linspace(-10, 5, 100)
# y1 = 5*x + 3
# y2 = 3*x - 7
# # 5x + 3 = 3x - 7
# # 2x = -10
# # x = -5
# x_intersect = -5
# y_intersect = 5*x_intersect + 3
# plt.plot(x, y1, 'b-', linewidth=2, label='y = 5x + 3')
# plt.plot(x, y2, 'r-', linewidth=2, label='y = 3x - 7')
# plt.plot(x_intersect, y_intersect, 'ko', markersize=8, label=f'Пересечение: ({x_intersect}, {y_intersect})')
# plt.title('Пересекающиеся прямые')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()


#6
# import numpy as np
# import matplotlib.pyplot as plt
#
# plt.figure(5)
# x = np.linspace(-2, 2, 500)
# y = np.linspace(-2, 2, 500)
# X, Y = np.meshgrid(x, y)
# R = np.sqrt(X**2 + Y**2)
# theta = np.arctan2(Y, np.abs(X))
# left_side = (X**2 + Y**2 - 3) * R + np.sin(8*R) * np.cos(6*theta)
# right_side = 0.75 * (np.sin(5*theta) - 1)
# Z = left_side - right_side
# plt.contour(X, Y, Z, levels=[0], colors='red', linewidths=2)
# plt.title('Неявная функция')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.grid(True, alpha=0.3)
# plt.axis('equal')
# plt.tight_layout()
# plt.show()

#7
# import numpy as np
# import matplotlib.pyplot as plt
# # Создаем сетку для x и y
# x = np.linspace(0, 2*np.pi, 50)
# y = np.linspace(1, 10, 50)
# X, Y = np.meshgrid(x, y)
# Z = np.sin(X)**2 * np.log(Y)
# # 1. Каркасная поверхность
# fig1 = plt.figure(figsize=(8, 6))
# ax1 = fig1.add_subplot(111, projection='3d')
# ax1.plot_wireframe(X, Y, Z, color='blue')
# ax1.set_title('Каркасная поверхность')
# plt.show()
# # 2. Поверхность с линиями уровня
# fig2 = plt.figure(figsize=(8, 6))
# ax2 = fig2.add_subplot(111, projection='3d')
# ax2.plot_surface(X, Y, Z, alpha=0.7)
# ax2.contour(X, Y, Z, zdir='z', offset=Z.min())
# ax2.set_title('Поверхность с линиями уровня')
# plt.show()
# # 3. Виды с разных точек
# fig3 = plt.figure(figsize=(10, 8))
# # Вид 1
# ax1 = fig3.add_subplot(221, projection='3d')
# ax1.plot_surface(X, Y, Z, alpha=0.7)
# ax1.view_init(30, 45)
# ax1.set_title('Вид 1')
# # Вид 2
# ax2 = fig3.add_subplot(222, projection='3d')
# ax2.plot_surface(X, Y, Z, alpha=0.7)
# ax2.view_init(60, 120)
# ax2.set_title('Вид 2')
# # Вид 3
# ax3 = fig3.add_subplot(223, projection='3d')
# ax3.plot_surface(X, Y, Z, alpha=0.7)
# ax3.view_init(10, 270)
# ax3.set_title('Вид 3')
# # Вид 4
# ax4 = fig3.add_subplot(224, projection='3d')
# ax4.plot_surface(X, Y, Z, alpha=0.7)
# ax4.view_init(80, 30)
# ax4.set_title('Вид 4')
# plt.tight_layout()
# plt.show()

#8
import numpy as np
import matplotlib.pyplot as plt
radius = 5
side = radius * np.sqrt(2)  # сторона квадрата
half_side = side / 2
# Вершины квадрата
square_x = [-half_side, half_side, half_side, -half_side, -half_side]
square_y = [-half_side, -half_side, half_side, half_side, -half_side]
# Окружность
theta = np.linspace(0, 2*np.pi, 100)
circle_x = radius * np.cos(theta)
circle_y = radius * np.sin(theta)
plt.figure(figsize=(8, 8))
plt.plot(circle_x, circle_y, 'r-', label='Окружность')
plt.plot(square_x, square_y, 'b-', label='Квадрат')
plt.axis('equal')  # Выравниваем масштабы
plt.grid(True)
plt.legend()
plt.title('Квадрат в окружности')
# Сохраняем с DPI=400
plt.savefig('square_in_circle.png', dpi=400)
plt.show()

