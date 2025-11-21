# nombur = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print("1dan boshlab 10gacha")
# for i in  nombur :
#     print(f" {i}dan 10 gacha")
# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# print("Dostlarim")
# for i in ismlar :
#     print(f"Salom {i}")
# for i in range (2,101,2 ):
#     print(i)
# ya = 0
# for i in range(1, 51):
#     ya = ya + i
# print("1 dan 50 gacha bo'lgan sonlar yig'indisi:", ya)
# matn = input("Matn kiriting: ")
# uzunlik = 0
# for belgi in matn:   
#     uzunlik += 1     
# print("Matn uzunligi:", uzunlik)
# sanoq = 0  # 3 ga bo‘linadigan sonlar soni
# for i in range(1, 51):      
#     if i % 3 == 0:          
#         print(i)            
#         sanoq += 1          
# print("Jami 3 ga bo'linadigan sonlar soni:", sanoq)
# matn = input("Matn kiriting: ")

# # Lotin + Kirill unli harflari
# unlilar = "aeiouаеёиоуыэюя"

# sanoq = 0  # Unli harflar soni

# for belgi in matn.lower():   # Bosh-kichik harfni tenglashtiramiz
#     if belgi in unlilar:     # Agar belgi unlilar ichida bo'lsa
#         sanoq += 1           # Hisoblagichni oshiramiz

# print("Unli harflar soni:", sanoq)

# s = [23, 67, 12, 89, 45, 34, 91, 56, 78 ]
# e_k = s[0]
# for i in s:
#     if i > e_k:
#         e_k = i
#         print("Eng katta son:", e_k)
# print(f"Eng katta son: {e_k}")
# Foydalanuvchidan son kiritishni so'raymiz
# son = input("Son kiriting: ")
# son = son.lstrip('-')
# yigindi = 0
# for raqam in son:
#     yigindi += int(raqam)
# print("Raqamlar yig'indisi:", yigindi)
# def faktaryal():
#     n = int(input("Istalgan sonni kiriting: "))
#     natija = 1
#     for i in range(1, n + 1):
#         natija *= i
#     return natija

# print(faktaryal())


# print("    Multiplikatsiya Jadvali")
# print("    ", end="")
# for i in range(1, 10 + 1):
#     print(f"{i:4}", end="")
# print()
# print("-" * 50)
# for satr in range(1, 11):
#     print(f"{satr:2} |", end="")

#     for ustun in range(1, 11):
#         print(f"{satr * ustun:4}", end="")
#     print()

# n = int(input("Piramida balandligini kiriting: "))
# for qator in range(1, n + 1):   
#     for boosh in range(n - qator):
#         print(" ", end="")
#     for yul in range(2 * qator - 1):
#         print("*", end="")

#     print()

# a = 0
# b = 1
# for i in range(10):
#     print(a, end=" ")   
#     a, b = b, a + b     
# 1 dan 100 gacha bo'lgan tub sonlarni topish

for son in range(2, 101):
    tub = True
    for i in range(2, son):
        if son % i == 0:
            tub = False
            break
    if tub:
        print(son)
