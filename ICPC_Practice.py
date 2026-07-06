#1

# def get_number( a):
#     i = len(a) - 1
#     res = 0
#     dec = 1
#     while i >= 0 and a[i] != ' ':
#         res += (int(a[i])) * dec
#         dec *= 10
#         i -= 1
#     return res
#
#
# n = int(input())
# rows = []
#
# while n > 0:
#     a = input()
#     rows.append(a)
#     n -= 1
# count = 0
# flag = True
#
# for str_val in rows:
#     if str_val[0] == 'e':
#         count += get_number(str_val)
#
#     else:
#          count -= get_number(str_val)
#
#     if count < 0:
#         flag = False
#         break
#
# if  flag:
#     print("chinazes")
# else:
#     print("debt")
#

#2
# data=input()
# numbers = [int(x) for x in data.split()]
#
# if(numbers[0]<numbers[1]):
#     print(numbers[0]+numbers[2])
# else:
#     print(numbers[0])

#3
# n = int(input())
# lr = []
#
# for i in range(n):
#     l, r = map(int, input().split())
#     lr.append((l, r, i))
#
# # Сортируем элементы по убыванию (l_i + r_i)
# # Элементы с большей суммой будут иметь большие значения
# lr_sorted = sorted(lr, key=lambda x: -(x[0] + x[1]))
#
# arr = [0] * n
# current_value = n
#
# for l, r, idx in lr_sorted:
#     arr[idx] = current_value
#     current_value -= 1
#
# print(*arr)



#1

def findMedian(a, b, c):
    if a > b: a, b = b, a
    if b > c: b, c = c, b
    if a > b: a, b = b, a
    return b

n, k = map(int, input().split())
arr = list(map(int, input().split()))

for _ in range(k):
    new_arr = []
    for i in range(n):
        left,current,right
        if(i==0):
            left=arr[n-1]
            current=arr[0]
            right=arr[1]
        elif(i==n-1):
            left = arr[n - 2]
            current = arr[n-1]
            right = arr[0]
        else:
         left = arr[i-1]
         current = arr[i]
         right = arr[(i+1)]
        new_arr.append(findMedian(left, current, right))
    arr = new_arr

print(*arr)