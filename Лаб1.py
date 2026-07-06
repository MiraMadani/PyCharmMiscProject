#1
#
# import math
# eps = 0.000001
#
# P = 1.0
# N = 0
#
# while True:
#     N += 1
#     P *= (2*N)/(2*N-1) * (2*N)/(2*N+1)
#     approx_pi = 2 * P
#     if abs(approx_pi - math.pi) < eps:
#         break
# print(f"Необхідна кількість множників: {N}")

#2

# def isSimple(a):
#     if (a < 8 and a != 4 and a != 6):
#         return True
#
#     elif (a >= 8 and a % 2 != 0 and a % 3 != 0 and a % 5 != 0 and a % 7 != 0):
#         return True
#     else:
#         return False
#
# temp=0;
# for j in range(2,101):
#     if(temp == j):
#         continue
#     if(isSimple(j)):
#         for i in range(2,101):
#             if(isSimple(i) and (abs(j-i))==2):
#                 print(j,i)
#                 temp=i
#
#     else:
#         continue


#3


# import random
#
# tickets = [[random.randint(0, 1) for _ in range(36)] for _ in range(15)]
# #tickets=[[1,1,1],[1,0,0],[0,1,0]]
# max_free = 0
# best_wagon = 0
#
# for i in range(3):
#     free = 0
#     for j in range(3):
#         if (j + 1) % 2 == 1 and tickets[i][j] == 0:
#             free += 1
#     if free > max_free:
#         max_free = free
#         best_wagon = i + 1
#
# print("Найбільше вільних нижніх місць у вагоні:", best_wagon)






#4
f = open("input.csv")
f2=open("output.csv", "w")

read_content = f.read()

words = read_content.split()
for word in words:
    if(len(word) > 3):
        f2.write(word+" ")

f.close()
f2.close()

