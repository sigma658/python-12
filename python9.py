# thisList = [1,2,3,475,"a","KN","TH", True]
# # # thisList.append("A")
# # # thisList.insert(2,"ADD")
# thisList.pop(4)
# # print(thisList)
# for a in range(len(thisList)):
#     print(thisList[a])
# list_cho_sigma_even = []
# # print(thisList[0])
# # print(thisList[-1])
# for a in thisList:
#     if a % 2 == 0:
#         print(a)
#         list_cho_sigma_even.append(a)

# print(list_cho_sigma_even)
# thisList = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# sigma = 0
# signo = 0
# for i in thisList:
#     if i %  2 == 0:
#         sigma += i
#     else:
#         signo += i
# print(sigma)
# print(signo)
# thisList = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,10,10]
# even = 0
# odd = 0
# for a in range(len(thisList)):
#     if a %  2 == 0:
#         even += 1
#     else:
#         odd += 1
# print(even)
# print(odd)
# thisList = [1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,10,10]
# solanxuathien = 0
# for a in thisList:
#     if a == 10:
#       solanxuathien += 1
# print(solanxuathien)
# solanxuathien = 0
# for a in thisList:
#     if a == 7:
#      print("true")
#      break



# print(thisDicts)
# a = thisDicts.get("model")
# print(thisDicts["model"])
# print(type(thisDicts))
# print(len(thisDicts))
# print(a)
# thisDicts["year"] = 2020
# print(thisDicts["year"])

# thisDicts["Add"] = "item"
# print(thisDicts)
# thisDicts.pop("item")
# print(thisDicts)
# del thisDicts["year"]  
# print (thisDicts)     
# for key,value in thisDicts.items():
#     print(key,value) 
# cart = {
#     "sữa": {
#         "price": 20,
#         "quantity": 2
#     },
#     "bánh": {
#         "price": 10,
#         "quantity": 5
#     },
#     "trái cây": {
#         "price": 15,
#         "quantity": 3
#     }
# }
# tongreal = 0
# for item in cart.values():
#     tongreal += item["price"] * item["quantity"]
# print(tongreal)

# classRoom = {
#     "class1": {
#         "name": "Lớp 1",
#         "students": ["Hải", "Hưng", "Hà"],
#         "teacher": "Cô Lan",
#         "Scores": {
#             "Math": 8.5,
#             "Literature": 9.0,
#             "English": 7.5
#         }
#     },
#     "class2": {
#         "name": "Lớp 2",
#         "students": ["Nam", "Nhi", "Nhiên"],
#         "teacher": "Cô Mai",
#         "Scores": {
#             "Math": 8.5,
#             "Literature": 9.0,
#             "English": 7.5
#         }
#     },
#     "class3": {
#         "name": "Lớp 3",
#         "students": ["An", "Bình", "Cường"],
#         "teacher": "Cô Hương",
#         "Scores": {
#             "Math": 8.5,
#             "Literature": 9.0,
#             "English": 7.5
#         }
#     }
# }
# for lop, b in classRoom.items():
#     print({lop}, {b['teacher']})

# print("Hoc sinh lop 1 :", classRoom["class1"]["students"])
# print("Diem toan cua lop 2:",classRoom["class2"]["Scores"]["Math"])
# so_luong_lop = len(classRoom)
# print(so_luong_lop)
# for sigmaboy in classRoom.values():
#     scores = sigmaboy["Scores"]
#     average = sum(scores.values()) / len(scores)
#     print(sigmaboy["name"], "- Điểm trung bình:", round(average, 2))
# myTuples = (1,2,3,4,"HCM",True)
# # print(type(myTuples))
# # print(myTuples[-1])
# # print(len(myTuples))
# # print(myTuples[0:6:2])
# # if "HCM" in myTuples:
# #     print("yes")
# # else:
# #     print("no")
# # x = list(myTuples)
# # # print(type(x))
# # # print(x)
# # # x[3]="HN"
# # # print(x)
# # # myTuples = tuple(x)   
# # # print(myTuples)
# # x.remove("HCM")
# # print(x)
# for i in range(len(myTuples)):
#     print(i)
#     print(myTuples[i])
# thisSet = {"HK","KJ","VL",}
# thisSet.add("SG")
# thisSet.remove("HCM")
# ssigma = 0
# tongle = 0
# sigmaodd = 0
# tongchan = 0
# x = list(tuple)
# for i in tuple:
#     if i % 2 == 0:
#         ssigma = ssigma + 1
#         tongchan = tongchan + i
#     else:
#         sigmaodd = sigmaodd + 1
#         tongle = tongle + i
# print("so luong cua le la",sigmaodd)
# print("so luong cua chan la",ssigma)
# print("tong chan",tongchan)
# print("tong le",tongle)
# tongtatca = tongle + tongchan
# nhonhat = min(tuple)
# lonnhat = max(tuple)
# print("tong tat ca la",tongtatca)
# print("so nho nhat la",nhonhat)
# print("so lon nhat la",lonnhat)
# newtuple = ()
# x = list(newtuple)
# tuples = (1, 4, 5, 8, 9, 10)
# for i in tuples:
#     if i % 3 ==0:
#         x.append(i)
#         mytuple = tuple(x)
#         print(mytuple)
#     else:
#         print('khong chiaa het cho 3 roi')
# sochan = 0
# inpu = int(input("Nhập các số nguyên, cách nhau bởi dấu cách: "))
# set = {inpu}
# for i in set:
#     if i % 2 == 0:
#         sochan += 1
# print("co",sochan,"so chan trong day so ma ban da nhap vao")
# Nhập số lượng phần tử
# gigachad = int(input("Nhập số lượng phần tử: "))
# sigma = set()
# for i in range(gigachad):
#     x = int(input(f"Nhập phần tử thứ {i+1}: "))
#     sigma.add(x)
# noooo = int(input("Nhập số lượng phần tử: "))
# sigma = set()

# for i in range(noooo):
#     x = int(input("Nhập số: "))
#     sigma.add(x)

# demle = 0
# for i in sigma:
#     if i % 2 != 0:
#         demle += 1

# print("Set:", sigma)
# print("Số lượng số lẻ:", demle)

# while True:
#    try:
#     numbers = int(input("Nhap vao 1 so nguyen: "))
#    except ValueError:
#     print("ban da nhap sai roi")
# while True:
#     try:
#      numbers = int(input("Nhap vao 1 so nguyen: "))
#      if numbers < 0:
#       print("day la so am")
#      elif numbers >= 0:
#        print("day la so duong")
#        break
#     except ValueError:
#       print("ban nhap sai roi")
# def add(a,b):
#     return a+b
# def mutiple (a,b):
#     return a * b
# while True:
#     chucnang = int(input("Vui long chon phep tinh:"))

#     if chucnang == 1:
#         print(add(1,2))
#     elif chucnang == 2:
#         print(mutiple(3,5))
#     else:
#         print("ban da nhap sai roi")
