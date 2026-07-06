#1
# import scipy.integrate as integrate
# import numpy as np
#
# #Перший спосіб
# result, error = integrate.quad(lambda x: x * np.log(x), 0, 1)
#
# print(f"∫x·ln(x)dx от 0 до 1 = {result:.6f}")
#
# #Другий спосіб
# from scipy.integrate import simpson
# import numpy as np
#
# x = np.linspace(1e-10, 1, 1000)  # избегаем 0
# y = x * np.log(x)
# result = simpson(y, x)
# print(f"simpson: {result:.6f}")

#2
# import scipy.integrate as integrate
# import numpy as np
#
# def integrand(y, x):
#     return x * np.cos(y)
#
# result, error = integrate.dblquad(
#     integrand,
#     0, np.pi/2,
#     lambda x: x - np.pi/3,
#     lambda x: x + np.pi/3
# )
#
# print(f"Прямое вычисление: {result:.6f}")

#3
# import numpy as np
# from scipy.optimize import approx_fprime
#
#
# def f(x):
#     return np.cos(x[0])
#
#
# x0 = np.array([np.pi / 2])
# epsilon = np.sqrt(np.finfo(float).eps)
#
# df1 = approx_fprime(x0, f, epsilon)[0]
#
# def df(x):
#     return approx_fprime(x, f, epsilon)[0]
#
# df2 = approx_fprime(x0, df, epsilon)[0]
#
# print(f"Перша похідна в π/2: {df1}")
# print(f"Друга похідна в π/2: {df2}")

#4
# import numpy as np
# from scipy.integrate import solve_ivp
# import matplotlib.pyplot as plt
# def ode_system(x, Y):
#     y, y1, y2 = Y
#     y3 = 2 - 3*y2 - 8*y1
#     return [y1, y2, y3]
# Y0 = [3, -2, 5]
# sol = solve_ivp(ode_system, [0, 10], Y0, t_eval=np.linspace(0, 10, 500))
# x = sol.t
# y = sol.y[0]
# yp = sol.y[1]
# ypp = sol.y[2]
# plt.figure(figsize=(10,6))
# plt.plot(x, y, label="y(x)")
# plt.plot(x, yp, label="y'(x)")
# plt.plot(x, ypp, label="y''(x)")
# plt.grid(True)
# plt.legend()
# plt.xlabel("x")
# plt.ylabel("values")
# plt.title("Solution of the ODE")
# plt.show()

#5
# #1 спосіб
# import numpy as np
# from scipy.linalg import solve
#
# A = np.array([[5,2,-1],
#               [3,0,2],
#               [1,-3,6]])
#
# b = np.array([3,2,1])
# x1 = solve(A, b)
# print("Спосіб 1 (solve):", x1)
# #2 спосіб
# from scipy.linalg import inv
# A_inv= inv(A)
# x2 = A_inv @ b
# print("Спосіб 2 (inv):", x2)
# #3 спосіб
# from scipy.linalg import lu_factor, lu_solve
# lu, piv = lu_factor(A)
# x3 = lu_solve((lu, piv), b)
# print("Спосіб 3 (LU):", x3)

#6
# #спосіб 1
# import numpy as np
# from scipy.linalg import lstsq
# A = np.array([[3, -2],
#               [5,  1],
#               [2,  0]])
#
# b = np.array([1, 1, 1])
# x1, residuals, rank, s = lstsq(A, b)
# print("1) lstsq:", x1)
#
# #спосіб 2
# from scipy.linalg import pinv
# A_pinv = pinv(A)
# x2 = A_pinv @ b
# print("2) pinv:", x2)
#
# #спосіб 3
# from scipy.linalg import solve
# AtA = A.T @ A
# Atb = A.T @ b
# x3 = solve(AtA, Atb)
# print("3) Normal equations:", x3)
#
# #спосіб 4
# from scipy.linalg import qr
# Q, R = qr(A, mode='economic')
# x4 = solve(R, Q.T @ b)
# print("4) QR:", x4)

#7
# #спосіб 1
# import numpy as np
# from scipy.linalg import norm
#
# A = np.array([
#     [5,  2, -1],
#     [3,  0,  2],
#     [1, -3,  6]
# ])
# # spectral norm = 2-норма матриці
# norm_builtin = norm(A, 2)
# print("Спектральна норма (SciPy norm):", norm_builtin)
#
#
#
# #спосіб 2
# import numpy as np
# from scipy.linalg import svd
#
# A = np.array([
#     [5,  2, -1],
#     [3,  0,  2],
#     [1, -3,  6]
# ])
# # SVD: A = U * Σ * V^T
# # spectral norm = найбільше σ
# U, s, Vt = svd(A)
# norm_definition = s[0]
#
# print("Спектральна норма (через SVD):", norm_definition)

#8
# import numpy as np
# from scipy.optimize import minimize_scalar, brute
# import matplotlib.pyplot as plt
#
# # Функція
# def f(x):
#     return (x - 5)**2 + (x - 2)**2
#
# # --- 1. SciPy minimize_scalar ---
# res1 = minimize_scalar(f)
# x_min1 = res1.x
# f_min1 = res1.fun
#
# # --- 2. Похідна через numpy.gradient ---
# # створюємо густу сітку
# xs = np.linspace(-10, 15, 10000)
# ys = f(xs)
# # чисельна похідна
# dydx = np.gradient(ys, xs)
# # точка, де похідна найближча до нуля
# i = np.argmin(np.abs(dydx))
# x_min2 = xs[i]
# f_min2 = ys[i]
#
# # --- 3. Brute-force SciPy ---
# x_min3 = brute(lambda v: f(v[0]), ranges=[(-10, 15)], Ns=500)[0]
# f_min3 = f(x_min3)
#
#
# print("1) minimize_scalar:", x_min1, f_min1)
# print("2) numpy.gradient derivative:", x_min2, f_min2)
# print("3) brute force:", x_min3, f_min3)
#
#
# # --- Plot ---
# plt.plot(xs, ys)
# plt.scatter([x_min1], [f_min1], label="minimum")
# plt.title("f(x) = (x - 5)^2 + (x - 2)^2")
# plt.grid()
# plt.legend()
# plt.show()

#9
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange, interp1d, CubicSpline

# Табличні дані
x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([5, -1, 3, 2, 0, 8])

# --------------------------
# 1) Поліном Лагранжа
# --------------------------
poly = lagrange(x, y)

# --------------------------
# 2) Лінійний сплайн (1-го степеня)
# --------------------------
spline1 = interp1d(x, y, kind='linear')

# --------------------------
# 3) Кубічний сплайн (3-го степеня)
# --------------------------
spline3 = CubicSpline(x, y)

# Сітка для графіків
xs = np.linspace(0, 5, 500)

# Обчислення значень
yl = poly(xs)
ys1 = spline1(xs)
ys3 = spline3(xs)

# --------------------------
# Графіки
# --------------------------
plt.figure(figsize=(10,6))

plt.plot(xs, yl, label="Лагранж", linewidth=2)
plt.plot(xs, ys1, label="Сплайн 1-го степеня", linestyle='--')
plt.plot(xs, ys3, label="Сплайн 3-го степеня", linestyle='-.')
plt.scatter(x, y, color='black', label="Табличні точки")

plt.title("Інтерполяція: Лагранж та сплайни 1-го і 3-го степенів")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()

