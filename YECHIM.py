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
sanoq = 0  # 3 ga bo‘linadigan sonlar soni

for i in range(1, 51):      
    if i % 3 == 0:          
        print(i)            
        sanoq += 1          

print("Jami 3 ga bo'linadigan sonlar soni:", sanoq)
