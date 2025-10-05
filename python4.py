# Thisdict = {}
# def so4():
#     SIGMASELECT = str(input("BẠN MUỐN CHỌN CHỈNH SỬA TÊN HAY SỐ ĐIỆN THOẠI(VIẾT RA ĐỪNG DÙNG SỐ)"))
#     if SIGMASELECT == ("TÊN"):
#        tencu = str(input("HÃY NHẬP TÊN CŨ CỦA BẠN"))
#        if tencu in Thisdict:
#         tenmoi = str(input("HÃY NHẬP TÊN MỚI CỦA BẠN"))
#         if tenmoi in Thisdict:
#           print("TÊN ĐÓ ĐÃ TỒN TẠI TRONG DANH BẠ")
#         else:
#            Thisdict[tenmoi] = Thisdict.pop(tencu)
#            print("ĐÃ ĐỔI THÀNH CÔNG")
#        else:
#            print("KHÔNG THẤY TÊN")
# def so3():
#    print("SAU ĐÂY LÀ NHỮNG NGƯỜI CÓ TRONG DANH BẠ CỦA BẠN")
#    if not Thisdict:
#        print("CÓ GÌ ĐÂU MÀ HIỂN THỊ XD ")
#    else:
#        print("DANH BẠ CỦA BẠN ĐÂY")
#        for ten,so_dien_thoai in Thisdict.items():
#         print(f" {ten} : {so_dien_thoai} ")
#         print("\n")
# def so2():
#     ten = input("Nhập tên cần tìm: ")
#     if ten in Thisdict:
#         print(f"Số điện thoại của {ten} là: {Thisdict[ten]}")
#     else:
#         print("Không tìm thấy liên hệ.")
# def so1():
#     ten = input("Nhập tên liên hệ: ")
#     if ten in Thisdict:
#         print("Liên hệ đã tồn tại.")
#     else:
#         so_dien_thoai = input("Nhập số điện thoại: ")
#         Thisdict[ten] = so_dien_thoai
#         print("Đã thêm thành công!")
# while True:
#  print("--ỨNG DỤNG QUẢN LÝ DANH BẠ--")
#  print("CHÚNG TÔI CÓ 4 CHỨC NĂNG \n 1.Thêm liên hệ mới (Nhớ ghi thêm tên và số điện thoại) \n 2.Thêm liên hệ mới (tên và số điện thoại) \n 3.Hiển thị toàn bộ danh bạ\n 4.Chỉnh sửa số điện thoại.")
#  SIGMALC = int(input("BẠN CHỌN DỊCH VỤ THỨ MẤY TỪ 1 ĐẾN 4:"))
#  if SIGMALC == 1:
#   so1()
#  elif SIGMALC == 2:
#   so2()
#  elif SIGMALC == 3:
#   so3()
#  elif SIGMALC == 4:
#   so4()
        