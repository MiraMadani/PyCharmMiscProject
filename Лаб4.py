# import pandas as pd
# import matplotlib.pyplot as plt
#
# #1
# df = pd.read_excel('vaccination_process_2021_regions.xlsx')
#
# region_col = df.columns[0]
# date_col = df.columns[1]
#
# print(f"Використовуємо стовпець '{region_col}' для областей")
# print(f"Використовуємо стовпець '{date_col}' для дат")
#
# # Знаходимо стовпець з Pfizer
# pfizer_col = None
# for col in df.columns:
#     if 'pfizer' in str(col).lower() or 'пфайзер' in str(col).lower():
#         pfizer_col = col
#         break
#
# if pfizer_col is None:
#     print("Стовпець з Pfizer не знайдено! Доступні стовпці:")
#     for i, col in enumerate(df.columns):
#         print(f"  {i}: '{col}'")
#     pfizer_col = df.columns[2] if len(df.columns) > 2 else df.columns[1]
#
# print(f"Використовуємо стовпець '{pfizer_col}' для даних Pfizer")
#
# # Конвертуємо дату
# try:
#     df[date_col] = pd.to_datetime(df[date_col], format='%d.%m.%Y', errors='coerce')
#     print("Дата успішно конвертована")
# except Exception as e:
#     print(f"Помилка конвертації дати: {e}")
#     # Спроба автоматичного розпізнавання
#     df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
#
# # Фільтруємо дані за вересень 2021 року
# september_2021 = df[(df[date_col].dt.month == 9) & (df[date_col].dt.year == 2021)]
#
# print(f"Знайдено {len(september_2021)} записів за вересень 2021")
#
# if len(september_2021) > 0:
#     # Групуємо за областю та підсумовуємо
#     pfizer_by_region = september_2021.groupby(region_col)[pfizer_col].sum().sort_values(ascending=False)
#
#     # Будуємо діаграму
#     plt.figure(figsize=(14, 10))
#     bars = plt.bar(pfizer_by_region.index, pfizer_by_region.values, color='lightblue', edgecolor='navy')
#
#     plt.title('Кількість щеплень вакциною Pfizer-BioNTech за областями\n(Вересень 2021)',
#               fontsize=16, fontweight='bold', pad=20)
#     plt.xlabel('Область', fontsize=12)
#     plt.ylabel('Кількість щеплень', fontsize=12)
#     plt.xticks(rotation=45, ha='right')
#     plt.grid(axis='y', alpha=0.3)
#
#     # Додаємо значення на стовпці
#
#     plt.tight_layout()
#     plt.show()
# else:
#     print("Не знайдено даних за вересень 2021 року!")
#     print("Доступні дати у файлі:")
#     print(df[date_col].dropna().dt.to_period('M').value_counts().sort_index())




#2
# import pandas as pd
# from datetime import datetime
#
# df = pd.read_excel('filter2.xlsx')
#
# # Приведення до формату дати
# df['Shelf_life'] = pd.to_datetime(df['Shelf_life'], errors='coerce', dayfirst=True)
#
# #Обчислення кількості днів до закінчення
# today = pd.Timestamp(datetime.now().date())
# df['Days_to_expire'] = (df['Shelf_life'] - today).dt.days
#
# #Створення стовпця Discount
# df['Discount'] = df['Days_to_expire'].apply(lambda x: 'Yes' if pd.notnull(x) and x < 3 else 'No')
#
#
# # 3. Вибірки:
#
# # 3.1. Усі товари, що підлягають уцінці
# discounted = df[df['Discount'] == 'Yes']
# print(discounted)
#
# # 3.2. Товари, виготовлені у Польщі та підлягають уцінці
# poland_discounted = df[(df['CountryOfOrigin'] == 'Poland') & (df['Discount'] == 'Yes')]
# print(poland_discounted)
#
# # 3.3. Milk "Good health", що не підлягають уцінці
# milk_goodhealth = df[(df['Product'] == 'Milk "Good health"') & (df['Discount'] == 'No')]
# print(milk_goodhealth)
#
# # 3.4. Товари, виготовлені в Україні і не підлягають уцінці
# ukraine_not_discounted = df[(df['CountryOfOrigin'] == 'Ukraine') & (df['Discount'] == 'No')]
# print(ukraine_not_discounted)
#
# # 3.5. Партії > 20 одиниць і підлягають уцінці
# big_lots_discounted = df[(df['Quantity'] > 20) & (df['Discount'] == 'Yes')]
# print(big_lots_discounted)
#
# # 3.6. Польща (>30) або Україна (уцінка)
# complex_filter = df[
#     ((df['CountryOfOrigin'] == 'Poland') & (df['Quantity'] > 30)) |
#     ((df['CountryOfOrigin'] == 'Ukraine') & (df['Discount'] == 'Yes'))
# ]
# print(complex_filter)
# # 3.7. Польща (ціна < 20) або (обсяг < 40 і уцінка)
# price_volume_filter = df[
#     ((df['CountryOfOrigin'] == 'Poland') & (df['Price'] < 20)) |
#     ((df['Quantity'] < 40) & (df['Discount'] == 'Yes'))
# ]
# print(price_volume_filter)


#3
# import pandas as pd
# import matplotlib.pyplot as plt
#
# df1 = pd.read_csv('students1.txt', sep='\t')
# df2 = pd.read_csv('students2.txt', sep='\t')
# df3 = pd.read_csv('students3.txt', sep='\t')
# df = pd.concat([df1, df2, df3], ignore_index=True)
# df = df.fillna(0)
# # Розрахунок коефіцієнтів кореляції для Іноземної мови
# foreign_lang_cols = ['Іноземна мова1', 'Іноземна мова2', 'Іноземна мова3']
# corr_matrix_lang = df[foreign_lang_cols].corr()
# print("\nКоефіцієнти кореляції між оцінками з іноземної мови (3 семестри):")
# print(corr_matrix_lang)
# # Кореляція між Програмування2 та БЖД
# corr_prog_bzhd = df['Програмування2'].corr(df['Безпека життєдіяльності та охорона праці'])
# print(f"\nКоефіцієнт кореляції між 'Програмування2' і 'Безпека життєдіяльності та охорона праці': {corr_prog_bzhd:.3f}")
#
#
# # Візуалізація зв’язку Програмування2 — БЖД
# plt.figure(figsize=(6, 5))
# plt.scatter(df['Програмування2'], df['Безпека життєдіяльності та охорона праці'], color='blue')
# plt.title('Зв’язок між Програмування2 та БЖД')
# plt.xlabel('Оцінка з Програмування2')
# plt.ylabel('Оцінка з БЖД')
# plt.grid(True)
# plt.show()

#

#4
import pandas as pd
flights = pd.read_csv("2008_rand.csv")
airports = pd.read_csv("airports.csv")

#Середня, мінімальна, максимальна відстань
print("1) Відстань (миль):")
print(f"   Середня = {flights['Distance'].mean():.2f}, мінімальна = {flights['Distance'].min()}, максимальна = {flights['Distance'].max()}")

#Перевірка максимальної відстані
max_f = flights[flights["Distance"] == flights["Distance"].max()]
print("\n2) Рейси з максимальною відстанню:")
print(max_f[["Year", "Month", "DayofMonth", "FlightNum", "Origin", "Dest", "Distance"]])



# Ті ж рейси (з такими ж номерами), але в інші дні
other_days = flights[flights["FlightNum"].isin(max_f["FlightNum"]) &
                     (flights["Distance"] != flights["Distance"].max())]
print(other_days)


#День тижня з найбільшою кількістю рейсів
print("\n3) Найбільше рейсів у день тижня №", flights["DayOfWeek"].value_counts().idxmax())
#Топ-5 місць відправлення у грудні

# Топ-5 місць відправлення у грудні
top5 = flights[flights["Month"] == 12]["Origin"].value_counts().head(5)
print("\n4) Топ-5 місць відправлення у грудні:")
print(top5)

# З’єднання з airports.csv для міст
merged = pd.merge(
    airports,
    top5.rename_axis("Origin").reset_index(name="Flights"),
    left_on="iata",
    right_on="Origin",
    how="inner"
)

print("\nВ яких містах ці аеропорти:")
print(merged[["city"]])


# Найбільша затримка при посадці
max_delay = flights.loc[flights["ArrDelay"].idxmax()]
print("\n5) Найбільша затримка при посадці:")
print(max_delay[["Year", "Month", "DayofMonth", "FlightNum", "Origin", "Dest", "ArrDelay"]])

