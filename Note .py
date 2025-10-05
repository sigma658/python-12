#  strMultiLine = """
# # HELLO,python
# # THIS Is a multi-line string
# # it can spawn multiple lines
# # """
# print(str[0])
# print(str[1])
# print(strMultiLine)
# print(str[0:5])
# print(str[0:5:2])
# for i in strMultiLine:
#     print(i)
# print(len(strMultiLine))
# print(ord("A"))
# print(ord("a"))
# print(chr(80))
# str = " hello , world"
# chuyển đổi chữ cái

# print(str.upper())
# print(str.lower())
# print(str.capitalize())
# print(str.title())
# print(str.swapcase())
# # kiểm tra chuỗi
# print(str.isalpha())  # Kiểm tra xem chuỗi có chỉ chứa chữ cái hay không
# print(str.isdigit())  # Kiểm tra xem chuỗi có chỉ chứa chữ số hay không
# print(str.isspace())  # Kiểm tra xem chuỗi có chỉ chứa khoảng trắng hay không
# print(str.strip())
# print(str.lstrip)
# print(str.rstrip)
# print(str.count('1'))
# tìm kiếm và thay thế một cái gì đó trong chuỗi
# print(str.count('1'))
# print(str.replace('hello', 'hi'))
# print(str.find('w'))
# print(str.index('z'))  # Tìm vị trí của ký tự 'w' trong chuỗi
# print(type(str.split()))

#zhien thi dong co tong lon ma ko dung index va sum
# max_sum = 0
# max_row_index = 0

# for i in range(len(matrix)):
#     row_sum = 0
#     for j in range(len(matrix[i])):
#       row_sum += matrix[i][j]
#     if row_sum > max_sum:
#         max_sum = row_sum
#         max_row_index = i

# print("Dong co tong lon nhat laf dong", max_row_index + 1, "voi tong la", max_sum)
#  hien thi cot co tong lon nhat
# max_sum = 0
# max_col_index = 0

# cols = len(matrix[0])
# rows = len(matrix)

# for j in range(cols):
#     col_sum = 0
#     for i in range(rows):
#         col_sum += matrix[i][j]
#     if col_sum > max_sum:
#         max_sum = col_sum
#         max_col_index = i
        
# print("Cột có tổng lớn nhất là ", max_col_index + 1, "voi tong la", max_sum)
class Hocsinh:
    def __init__(self,ten,tuoi,lop):
        self.ten = ten
        self.tuoi = tuoi
        self.lop = lop
    def gioithieu(self):
        print("toi ten la",self.ten)


hs1 = Hocsinh("An",15,"10A2")
hs1.gioithieu()
        