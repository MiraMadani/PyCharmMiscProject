import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simpson
import pandas as pd


# -----------------------------
# Підінтегральна функція
# -----------------------------
def f(x, y):
    return np.sqrt(np.maximum(y - x ** 2, 0))


# -----------------------------
# 1. Кубатурна формула Сімпсона (2D)
# -----------------------------
import numpy as np

def simpson_cubature(f, ax, bx, ay_func, by_func, nx=100, ny=100):


    x = np.linspace(ax, bx, nx + 1)
    hx = (bx - ax) / nx

    total = 0.0

    for i, xi in enumerate(x):

        ay = ay_func(xi)
        by = by_func(xi)

        y = np.linspace(ay, by, ny + 1)
        hy = (by - ay) / ny

        fy = f(xi, y)

        coeff_y = np.ones(ny + 1)
        coeff_y[1:-1:2] = 4
        coeff_y[2:-1:2] = 2

        inner_integral = (hy / 3) * np.sum(coeff_y * fy)

        wx = 4 if i % 2 == 1 else 2
        if i == 0 or i == nx:
            wx = 1


        total += wx * inner_integral

    return (hx / 3) * total

# функція інтегрування
def f(x, y):
    return np.sqrt(y - x**2)

# межі для y: від x^2 до 4
ay = lambda x: x**2
by = lambda x: 4
res = simpson_cubature(f, -2, 2, ay, by, nx=200, ny=200)
print("Результат інтегралу =", res)




# -----------------------------
# 2. Повторний інтеграл Сімпсона
# -----------------------------
def iterated_simpson(N):
    x = np.linspace(-2, 2, N)
    total = []

    for xi in x:
        y = np.linspace(xi ** 2, 4, N)
        vals = f(xi, y)
        inner = simpson(vals, y)
        total.append(inner)

    return simpson(total, x)
print("Simpson N=10: ")
print(iterated_simpson(10))
print("Simpson N=100: ")
print(iterated_simpson(100))

# # -----------------------------
# # 3. 3D графік функції
# # -----------------------------
# def plot_3D():
#     x = np.linspace(-2, 2, 200)
#     y = np.linspace(0, 4, 200)
#     X, Y = np.meshgrid(x, y)
#
#     Z = f(X, Y)
#     Z[Y < X ** 2] = np.nan
#
#     fig = plt.figure(figsize=(8, 6))
#     ax = fig.add_subplot(111, projection='3d')
#     ax.plot_surface(X, Y, Z)
#     ax.set_title("3D графік f(x,y) = sqrt(y - x^2)")
#     ax.set_xlabel("x")
#     ax.set_ylabel("y")
#     ax.set_zlabel("f(x,y)")
#     plt.show()
#
# plot_3D()

# -----------------------------
# 4. Порівняння результатів
# -----------------------------
Ns = [11, 21, 41, 81]
results = []

for N in Ns:
    r1= simpson_cubature(f, -2, 2, ay, by, N, N)
    r2 = iterated_simpson(N)
    results.append([N, r1, r2, abs(r1 - r2)])

df = pd.DataFrame(results, columns=["N", "Simpson 2D", "Iterated", "Difference"])
print(df)


