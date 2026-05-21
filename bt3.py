# Input : 
# room_check : kiểu int
# chair_in_col : kiểu int
# chair_in_row: int
#Edge case: 
# Bẫy 1: Số lượng phòng ko hợp lệ:
# kiểm tra room_check <=0 : In ra thông báo và kết thúc chương trình 
# Bẫy 2: Số hàng hoặc số ghế ko hợp lệ
# kiểm tra room_chair <= 0 hoặc chair_in_row <=0 : In ra thông báo và bỏ qua phòng đó bằng continue 
# Bẫy 3; Phòng quá lớn:
# Kiểm tra room_chair >= 10 hoặc chair_in_row >=10 : In ra thông báo dừng lại bằng break
# Sau khi check xong thì in ra với cách sử dụng vòng lặp lồng nhau và in ra dấu * 
room_check = int(input("Nhập số lượng phòng học cần kiểm tra:"))
if room_check <=0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for i in range(room_check):
        print(f"--- Phòng học {i} ---")
        chair_in_col = int(input("Nhập số hàng ghế của 1 dòng:"))
        chair_in_row = int(input("Nhập số ghế trên 1 hàng:"))
        if chair_in_col <= 0 or chair_in_row <= 0:
            print("Dữ Liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if chair_in_row >=10 or chair_in_col >=10:
            print("Phòng quá lớn. Dừng nhập dữ Liệu")
            break
        for row in range(chair_in_col):
            print("*" * chair_in_row)