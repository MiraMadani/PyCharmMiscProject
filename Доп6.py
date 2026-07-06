
#1
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy import ndimage
# import imageio.v2 as imageio
#
# img = imageio.imread("image.jpg")
#
# # --- Гауссов фільтр ---
# # Застосовуємо гаусів фільтр до кожного кольорового каналу окремо
# gauss = np.zeros_like(img)
# for channel in range(3):  # RGB канали
#     gauss[:, :, channel] = ndimage.gaussian_filter(img[:, :, channel], sigma=2)
#
# # --- Фільтр 1/9 матриця 3×3 ---
# blur_kernel = np.ones((3, 3)) / 9
# blur = np.zeros_like(img)
# for channel in range(3):  # RGB канали
#     blur[:, :, channel] = ndimage.convolve(img[:, :, channel], blur_kernel)
#
# # Візуалізація
# plt.figure(figsize=(12, 4))
# plt.subplot(1, 3, 1); plt.imshow(img); plt.title("Original")
# plt.subplot(1, 3, 2); plt.imshow(gauss); plt.title("Gaussian")
# plt.subplot(1, 3, 3); plt.imshow(blur); plt.title("1/9 blur")
# plt.show()

#2
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
import imageio.v2 as imageio

# Завантаження зображення
img = imageio.imread("image.jpg").astype(float)

# Ядро різкості
sharpen_kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
], dtype=float)
# Застосовуємо згортку до всіх каналів одразу
sharpen = np.zeros_like(img)
for c in range(3):
    sharpen[:, :, c] = ndimage.convolve(img[:, :, c], sharpen_kernel, mode='reflect')
# Коректне обрізання і конвертація назад до uint8
sharpen = np.clip(sharpen, 0, 255).astype(np.uint8)
plt.imshow(sharpen)
plt.axis("off")
plt.show()


#3
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy import ndimage
# import imageio.v2 as imageio
#
# # Завантажуємо зображення
# img = imageio.imread("image.jpg")
# img_gray = img.mean(axis=2)  # Ч/Б
#
# # Ядро Лапласа
# laplace_kernel = np.array([
#     [0, 1, 0],
#     [1, -4, 1],
#     [0, 1, 0]
# ])
#
# # Застосовуємо фільтр Лапласа
# edges_laplace = ndimage.convolve(img_gray, laplace_kernel)
# # Інвертуємо для чорних границь на білому фоні
# edges_inverted = 255 - np.abs(edges_laplace)
# plt.imshow(edges_inverted, cmap="gray")
# plt.title("Границі (Лаплас)")
# plt.show()

#4
# import numpy as np
# import matplotlib.pyplot as plt
# import pandas as pd
# from scipy.optimize import curve_fit
#
# df = pd.read_excel('inflation.xlsx', sheet_name='Лист1')
#
# years =  df['рік']
# infl   = df['За рік']
#
# # Зсуваємо вісь років, щоб уникнути похибок під час апроксимації
# x = years - years.mean()
# y = infl
#
# # 2. Квадратична функція для апроксимації
# def quad(x, a, b, c):
#     return a*x**2 + b*x + c
#
# # 3. Підбір найкращих коефіцієнтів (квадратична аппроксимація)
# popt, pcov = curve_fit(quad, x, y)
# a, b, c = popt
#
# # 4. Прогноз на наступний рік
# next_year = years.max() + 1
# next_x = next_year - years.mean()
# prediction = quad(next_x, a, b, c)
#
#
# # 5. Побудова графіка
# x_fit = np.linspace(x.min(), x.max(), 300)
# y_fit = quad(x_fit, a, b, c)
#
# plt.figure(figsize=(10,6))
# plt.scatter(years, infl, label="Вихідні дані", s=70)
# plt.plot(years.mean()+x_fit, y_fit, label="Квадратична апроксимація", linewidth=2)
#
# plt.scatter([next_year], [prediction], marker='X', s=200,
#             label=f"Прогноз {next_year}: {prediction:.2f}%")
#
# plt.xlabel("Рік")
# plt.ylabel("Індекс інфляції (%)")
# plt.title("Квадратична апроксимація інфляції України")
# plt.grid(True)
# plt.legend()
# plt.show()
#
