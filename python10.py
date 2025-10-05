
# f = open('HELLO.txt', 'w')
# f.write("HELLO, PYTHON")
# f.close()
# f = open('HELLO.txt', 'r')
# print(f.read())
# f.close()
# f = open('lines.txt', 'w')
# f.write("Line1\nLine2\nLine3\n")
# f.close()
# f = open('lines.txt', 'r')
# lines = f.readlines()
# f.close()
# GH = len(lines)
# sigma = 1
# for line in lines:
#     print(f"Dòng {sigma}: {line.strip()}")
#     sigma += 1
# f = open('HELLO.txt', 'w')
# f.write("HELLO, PYTHON")
# f.close()
# f = open('HELLO.txt', 'r')
# print(f.read())
# f.close()
# f = open('lines.txt', 'w')
# f.write("Line1\nLine2\nLine3\n")
# f.close()
# f = open('lines.txt', 'r')
# lines = f.readlines()
# f.close()
# GH = len(lines)
# sigma = 1
# for i in lines:
#     print(f"Dòng {sigma}: {i.strip()}")
# #     sigma += 1
# # print(GH)
# # gh = []

# # So_luong = int(input("NHAP SO LUONG TEN BAN MUON: "))
# # for i in range (So_luong):
# #     SIGMA = str(input(f"NHAP TEN THU {i+1}: "))
# #     gh.append(SIGMA + "\n")

# # with open("names.txt", "w") as f:
# #   f.writelines(gh)
# str = "HELLO,WORLD"
#Bai so 1

# for i in AYO:
#     print(i)
#Bai so 2
# SIGMA = len(AYO)
# print("SO KY TU DA NHAP LA", SIGMA)
#Bai so 3
# So_hoa = 0
# So_thuong  = 0
# for i in AYO:
#     if i.isupper():
#         So_hoa += 1
#     elif i.islower():
#         So_thuong +=1
# print("ky tu hoa co:", So_hoa)
# print("ky tu thuong co:", So_thuong)
#Bai so 4
# for i in AYO:
#     if i.isdigit():
#         print("no co chu so")
#         break
#     else:
#         print("no ko co chu so")
#Bai so 5
# print(AYO[::-1])
#Bai so 6
#in hoa
# print(AYO.upper())
# #in thuong
# print(AYO.lower())
#BAI SO 7
# print(max(AYO.split(), key=len))
#Bai so 8
# GH = "o"
# print(AYO.count("o"))
#Bai so 9
# letters = ""
# digits = ""

# for i in AYO:
#     if i.isalpha():
#         letters += i
#     elif i.isdigit():
#         digits += i

# print("Chữ:", letters)
# print("Số:", digits)
#Bai so 10

# print(''.join(dict.fromkeys(AYO)))


# matrix = [
#     [1,2,3,4,5],  
#     [6,7,8,9,10],
#     [11,12,13,14,15],
#     [16,17,18,19,20],
#     [21,22,23,24,25],
# ]
# # 2. TÍNH TỔNG TỪNG DÒNG rows
# for i in range(len(ANH)):
#     sigma= 0
#     for number in ANH[i]:
#         sigma += number
#     print("Tổng dòng", i, "là:", sigma)

# # 3. TÍNH TỔNG TỪNG CỘT columns
# for a in range(3):  
#     gigachad = 0
#     for i in ANH:
#         gigachad += i[a]
#     print("Tổng cột", a, "là:", gigachad)
# sigma = 0      # 
# sigma_le = 0   

# for i in range(len(ANH)):
#     for number in ANH[i]:
#         if number % 2 == 0:
#             sigma += number      
#         else:
#             sigma_le += number  
# print( sigma_le)
# print( sigma)
# #6
# print("#6 Tong chan & le tung cot:")
# for j in range(len(ANH[0])):
#     chan = le = 0
#     for i in range(len(ANH)):
#         if ANH[i][j] % 2 == 0:
#             chan += ANH[i][j]
#         else:
#             le += ANH[i][j]
#     print(f"  Cot {j}: chan = {chan}, le = {le}")

# # #7 
# count_chan = count_le = 0
# for row in ANH:
#     for num in row:
#         if num % 2 == 0:
#             count_chan += 1
#         else: 
#             count_le += 1
# print("#7 So chan:", count_chan, "- So le:", count_le)

# # #8 
# print("#8 Dem chan & le tung dong:")
# for i in range(len(ANH)):
#     chan = le = 0
#     for num in ANH[i]:
#         if num % 2 == 0:
#             chan += 1
#         else:
#             le += 1
#     print(f"  Dong {i}: chan = {chan}, le = {le}")

# # #9 
# print("#9 Dem chan & le tung cot:")
# for j in range(len(ANH[0])):
#     chan = le = 0
#     for i in range(len(ANH)):
#         if ANH[i][j] % 2 == 0:
#             chan += 1
#         else:
#             le += 1
#     print(f"  Cot {j}: chan = {chan}, le = {le}")
#10



# SIGMA = [sum(row) for row in matrix]
# GIGACHAD = SIGMA.index(max(SIGMA))
# print(matrix[GIGACHAD])

# #11

# SIGMA = matrix[0][0] + matrix[1][0] + matrix[2][0]
# SIGMA2 = matrix[0][1] + matrix[1][1] + matrix[2][1]
# SIGMA3 = matrix[0][2] + matrix[1][2] + matrix[2][2]

# # So sánh và in ra cột lớn nhất
# if SIGMA >= SIGMA2 and SIGMA >= SIGMA3:
#     print( [matrix[0][0], matrix[1][0], matrix[2][0]])
# elif SIGMA2 >=SIGMA and SIGMA2 >= SIGMA3:
#     print( [matrix[0][1], matrix[1][1], matrix[2][1]])
# else:
#     print([matrix[0][2], matrix[1][2], matrix[2][2]])
#1
# dodai = int(input("Hay dien do dai cua hinh chu nhat "))
# chieurong = int(input("Hay dien chieu rong cua hinh chu nhat "))
# class Rectangle:
#     def __init__(self, dodai, chieurong ):
#         self.length = dodai
#         self.width = chieurong
#     def area(self):
#         return self.length * self.width
#     def perimeter(self):
#         return 2 * (self.length + self.width)
# Rect = Rectangle(dodai,chieurong)
# print(Rect.area())
#2
# average = 0
# class Hocsinh:
#     def __init__(self, diemvan, diemanhvan, diemtoan, ten, tuoi):
#       self.english = diemanhvan
#       self.math = diemtoan
#       self.Vietnamese = diemvan
#       self.ten = ten
#       self.tuoi = tuoi

#     def tinhtrungbinh(self):
#         return (self.english + self.Vietnamese + self.math)/3
        
    
#     def xeploaihs(self):
#         dtb = self.tinhtrungbinh()
#         if dtb >= 8.5:
#             return "Giỏi"
#         elif dtb >= 6.5:
#             return "Khá"
#         elif dtb >= 5:
#             return "Trung bình"
#         else:
#             return "Yếu"

# hs = Hocsinh(10,9,10,"sigma",9)
# print(hs.tinhtrungbinh())
# print(hs.xeploaihs())

# class Product:
#     def __init__(self, name, price, conban):
#         self.name = name
#         self.price = price
#         self.conban = conban

#     def thongtin(self):
#         if self.conban:
#             print("còn hàng")
#         else:
#             print("hết hàng")
        

# def them_san_pham(products):
#     name = str(input("nhập tên sản phẩm bạn muốn thêm:"))
#     price = int(input("Vui lòng nhập số tiền:"))
#     conban_input = input("Vui lòng nhập trạng thái hàng):").lower()
#     conban = True if conban_input == 'c' else False
#     products.append(Product(name, price, conban))
#     print("Đã thêm thành công")

# def xoa_san_pham(products):
#     for i in products:
#       i.remove()
# def sap_xep():
#     products.sort()
# def tim_kiem_theo_ten(products):
#     kI = input("Nhập tên sản phẩm cần tìm: ")
#     found = False
#     for i in products:
#         if kI.lower() in i.name.lower():
#             i.thongtin()
#             found = True
#     if not found:
#         print("Không tìm thấy sản phẩm phù hợp.")



# products = [
#     Product("Laptop SIGMA", 18000000,True),
#     Product("Khoi Nguyen",1800000,True),
#     Product("SIGMA", 900000, False),
#     Product("ANhMinh",1000000000,True),
#     Product("Con chuot",90000,True)
# ]
    
# them_san_pham(products)
# sap_xep()


# for i in products:
#     print(i.name , i.price, i.conban)
# for i in products:
#     if i.conban:
#         i.thongtin()
# most_expensive = max(products, key=lambda p: p.price)
# print("\nSản phẩm có giá cao nhất:")
# most_expensive.thongtin()

# class DongVat:
#     def __init__(self,ten,loai):
#         self.ten = ten
#         self.loai = loai

#     def keu(self):
#         print(f"{self.ten}dang keu")
#     def thongtin(self):
#         print(f"toi la {self.ten},thuoc loa{self.loai}")

# meo1 = DongVat("SIgma", "Meo ngoai hanh tinh", "trang")
# print(meo1.ten, meo1.loai, meo1.mau)
# meo1.keu()
# meo1.thongtin()
# class Meo(DongVat):
#     def __init__(self,ten,giong_meo):
#         super().__init__(ten, "meo")
#         self.giong_meo = giong_meo
#     def keu(self):
#         print(f"{self.ten} hello")
# meo2 = Meo("Yumi","MEO ta")
# print(meo2.ten, meo2.giong_meo)
# meo2.keu()
# class Conthu:
#     def __init__(self,tên,cân_nặng,chiều_cao):
#         self.tên = tên
#         self.cân_năng = cân_nặng
#         self.chiều_cao = chiều_cao
#     def ăn(self):
#         print(f"{self.tên} đang ăn")
#     def sủa(self):
#         print(f"{self.tên} đang sủa")
# độngvật1 = Conthu("SIGMA","60kg","1m")
# print(độngvật1.tên, độngvật1.cân_năng)
# độngvật1.sủa()
# class VanDongVien:
#     def __init__(self, ten, tuoi, monthethao):
#         self.ten = ten
#         self.tuoi = tuoi
#         self.monthethao = monthethao

#     def in_thong_tin(self):
#         print(f"Tên: {self.ten}")
#         print(f"Tuổi: {self.tuoi}")
#         print(f"Môn thể thao: {self.monthethao}")


# class ChayBo(VanDongVien):
#     def __init__(self, ten, tuoi, quangduong, thoigian):
#         super().__init__(ten, tuoi, "Chạybộ")
#         self.quangduong = quangduong  
#         self.thoigian = thoigian      

#     def tinhtocdotrungbinh(self):
#             return self.quangduong / self.thoigian
    

#     def in_thong_tin(self):
#         super().in_thong_tin()
#         print(f"Quãng đường chạy: {self.quangduong}")
#         print(f"Thời gian chạy: {self.thoigian}")
#         print(f"Tốc độ trung bình: {self.tinhtocdotrungbinh():.2f}")


# class BoiLoi(VanDongVien):
#     def __init__(self, ten, tuoi, sovong, chieudaidongho):
#         super().__init__(ten, tuoi, "Bơi lội")
#         self.sovong = sovong
#         self.chieudaidongho = chieudaidongho  

#     def tinhquangduongboi(self):
#         return self.sovong * self.chieudaidongho

#     def in_thong_tin(self):
#         super().in_thong_tin()
#         print(f"Số vòng bơi: {self.sovong}")
#         print(f"Chiều dài hồ bơi: {self.chieudaidongho} m")
#         print(f"Tổng quãng đường đã bơi: {self.tinhquangduongboi()} m")



# chay1 = ChayBo("SIgMA", 25, 10, 1.5)  
# chay1.in_thong_tin()

# print("\n")
# boi1 = BoiLoi("SKIBIDI", 22, 20, 50)  

# boi1.in_thong_tin()
# import math
# #abs - tra ve so duong
# z = abs(10)
# print(z)

# #pow - tra ve luy thua
# w = pow(2,3)
# print(w)

# #sqrt - tra ve can bac hai
# a = math.sqrt(64)
# print(a)
# #lam tron len
# b = math.ceil(3.2)
# print(b)
# def giaithua(n):
#     if n == 0:
#         return 1
#     else:
#         return n * giaithua(n-1)
# print(giaithua(5))




def check(SIGMA):
    a, b = 1, 1
    for _ in range(100): 
        if a == SIGMA:
            return True
        a, b = b, a + b
    return False
SIGMA = int(input("pls enter a number:"))
while SIGMA > 100:
    print("SO Khong hop le")
    SIGMA = int(input("pls enter a number again:"))
    
print("YES" if check(SIGMA) else "NO")