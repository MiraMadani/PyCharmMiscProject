#1
# import sympy as sp
#
# # Оголошуємо змінну
# a = sp.Symbol('a', real=True)
#
# # Початковий вираз
# expr = ((a**3 - 6*a**2 + 12*a - 8) * (a**2 - 5) * (a + 1))**(1/4) / ((a**2 - 4*a + 3) / (a + 1)**(1/4))
#
# # Спрощення виразу
# simplified_expr = sp.simplify(expr)
#
# # Обчислення значення при a = 6
# value_at_6 = simplified_expr.subs(a, 6)
#
# # Вивід результатів
# print("Спростили вираз:")
# sp.pprint(simplified_expr)
#
# print("\nЗначення при a = 6:")
# print(value_at_6.evalf())

#2
# import sympy as sp
#
# # Змінна
# x = sp.Symbol('x', real=True)
#
# # Рівняння
# eq = sp.Eq(sp.exp(4*x) - sp.exp(2*x), 1)
#
# # Розв'язок
# solutions = sp.solve(eq, x)
#
# # Вивід
# print("Розв’язки рівняння:")
# for s in solutions:
#     sp.pprint(s)

#3
# import sympy as sp
#
# x, y, z = sp.symbols('x y z')
#
# # Система рівнянь
# eqs = [
#     sp.Eq(x + y + z, 1),
#     sp.Eq(x*y + y*z + z*x, 1),
#     sp.Eq(x*y*z, 1)
# ]
#
# # Розв'язання системи
# solutions = sp.solve(eqs, (x, y, z), dict=True)
#
# for s in solutions:
#      sp.pprint(s)

#4
# import sympy as sp
#
# x, a, n = sp.symbols('x a n', real=True, positive=True)
#
# expr = ((x**n - a**n) - n*a**(n-1)*(x - a)) / (x - a)**2
#
# # ось тут обчислюється границя
# limit_expr = sp.limit(expr, x, a)
#
# sp.pprint(limit_expr)

#5
# import sympy as sp
#
# x = sp.Symbol('x', real=True)
# expr = sp.atan(1 / (1 - x))
# limit_left = sp.limit(expr, x, 1, dir='-')
#
# sp.pprint(limit_left)


#6
# import sympy as sp
#
# x, y = sp.symbols('x y')
#
# f = x**3 - x*y
#
# M = {x: 1, y: 1}
#
# # 1) Градієнт функції
# grad_f = [sp.diff(f, x), sp.diff(f, y)]
# grad_M = [g.subs(M) for g in grad_f]
#
# print("1) ∇f(M) =", grad_M)
# # 2) Похідна за напрямом вектора a = (-1, 4)
# a = sp.Matrix([-1, 4])
# a_unit = a / sp.sqrt(a.dot(a))  # одиничний вектор
# grad_vec = sp.Matrix(grad_M)
# D_a_f = grad_vec.dot(a_unit)
# print("2) D_a f(M) =", sp.simplify(D_a_f))
# # 3) Висновок про зростання / спадання
# if D_a_f > 0:
#     trend = "зростає"
# elif D_a_f < 0:
#     trend = "спадає"
# else:
#     trend = "не змінюється"
#
# print(f"3) Функція {trend} у напрямку вектора a.")

# #7
# import sympy as sp
#
# x, y = sp.symbols('x y', positive=True)
#
# f = sp.exp(x**2 + y**2) / sp.sqrt(x*y)
#
# f_x = sp.diff(f, x)
# f_y = sp.diff(f, y)
#
# f_xx = sp.diff(f_x, x)
# f_yy = sp.diff(f_y, y)
# f_xy = sp.diff(f_x, y)  # змішана
# f_yx = sp.diff(f_y, x)  # має збігатись із f_xy
#
# f_x_s = sp.simplify(f_x)
# f_y_s = sp.simplify(f_y)
# f_xx_s = sp.simplify(f_xx)
# f_yy_s = sp.simplify(f_yy)
# f_xy_s = sp.simplify(f_xy)
#
# print("f_x =", f_x_s)
# print("f_y =", f_y_s)
# print("f_xx =", f_xx_s)
# print("f_yy =", f_yy_s)
# print("f_xy =", f_xy_s)

#8
# import sympy as sp
#
# x = sp.Symbol('x')
# y = sp.Function('y')
#
# eq = sp.Eq(sp.diff(y(x), x, 3) - y(x), x * sp.exp(x))
#
# sol = sp.dsolve(eq)
# sp.pprint(sol)

#9
# import sympy as sp
#
# x, t, a = sp.symbols('x t a', real=True)
# u = -1/(2*a) * sp.exp(-a*sp.sqrt((x - t)**2))
#
# u_xx = sp.diff(u, x, 2)
#
# eq = sp.simplify(u_xx - a**2 * u)
#
# sp.pprint(eq)

#10
# import sympy as sp
#
# x = sp.symbols('x')
# f = x**3 / (x**2 - x + 10)
# F_auto = sp.integrate(f, x)
# sp.pprint(F_auto)
# check = sp.simplify(sp.diff(F_auto, x) - f)
# print("\nПеревірка (diff(F) - f) =")
# sp.pretty_print(check)   # очікуємо 0

#11
# import sympy as sp
#
# x = sp.symbols('x')
# f = x**4 * sp.exp(2*x)
#
# I = sp.integrate(f, (x, 0, 1))
#
# print("Визначений інтеграл від 0 до 1:")
# sp.pprint(sp.simplify(I))


#12
# import sympy as sp
# u, v = sp.symbols('u v')
# x1 = 8 + (3 + sp.cos(v)) * sp.cos(u)
# y1 = 3 + sp.sin(v)
# z1 = 4 + (3 + sp.cos(v)) * sp.sin(u)
#
# x2 = 0.4 + (0.3 + sp.cos(v)) * sp.cos(u)
# y2 = 0.4 + sp.sin(v)
# z2 = 0.4 + (0.3 + sp.cos(v)) * sp.sin(u)
#
# # Будуємо обидві поверхні на одному графіку
# p1 = sp.plotting.plot3d_parametric_surface(
#     x1, y1, z1, (u, 0, 2*sp.pi), (v, 0, 2*sp.pi),
#     show=False, title="Дві параметричні поверхні",
#     xlabel='x', ylabel='y', zlabel='z',
#     surface_color='blue'
# )
# p2 = sp.plotting.plot3d_parametric_surface(
#     x2, y2, z2, (u, 0, 2*sp.pi), (v, 0, 2*sp.pi),
#     show=False,
#     surface_color='red'
# )
# p1.append(p2[0])
# p1.show()