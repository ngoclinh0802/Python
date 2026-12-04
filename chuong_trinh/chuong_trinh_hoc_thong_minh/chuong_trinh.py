
# In ngày tháng
def xem_lich():
    thang=int(input(" Nhập tháng: "))
    if thang<1 or thang>12:
        print("Tháng không hợp lệ")
    else:
        if thang in [1,3,5,7,8,10,12]:
            print(f"Tháng {thang} có 31 ngày")
        elif thang in (4,6,9,11):
            print(f"Tháng {thang} có 30 ngày")
        else:
            nam=int(input("Nhập năm: "))
            if (nam %4==0 and nam %100!=0) or (nam %400==0):
                print(f"{nam} là năm nhuận nên Tháng {thang} có 29 ngày")
            else:
                print(f"{nam} là năm không nhuận nên Tháng {thang} có 28 ngày")
        
            
# Nhập giờ làm và tính lương.nếu h lớn hơn 40 thì *1,5
def tinh_luong():
    gio_lam= float(input("Nhập giờ làm: "))
    luong=float(input("Nhập số lương theo giờ: "))

    if gio_lam<0 or luong<0:
        print("Giờ làm hoặc lương Không hợp lệ,vui lòng nhập lại")
    else:
        if gio_lam<=40:
            tong_luong= gio_lam*luong
        else:
            tong_luong=40*luong+(gio_lam-40)*1.5*luong
        print("Tổng tiền lương là:",tong_luong)
    
# danh sách lương theo thứ tự tăng dần
def ds_thu_tu_luong():
    so_luong=int(input("Nhập số lượng nhân viên: "))
    luong=[]
    for i in range(so_luong):
        luong_nhan_vien=(float(input(f"Nhập lương nhân viên {i+1}: ")))
        luong.append(luong_nhan_vien)
    luong.sort()
    print("Danh sách lương theo thứ tự tăng dần:",luong)
    
    
    
    
# danh sách lương của nhân viên và in ra tên đã được viết hoa chữ cái đầu,in ra tên lót và tên nhân viên
def xu_li_ten():
    ten=input("Nhập họ tên nhân viên: ").strip()
    ten=ten.title()
    tach = ten.split()
    ho_ten_lot = " ".join(tach[:-1])
    ten_chinh = tach[-1]

    print("Họ và tên lót của nhân viên là:", ho_ten_lot)
    print("Tên của nhân viên là:", ten_chinh)
    print("Họ tên đầy đủ của nhân viên là:", ten)

# Tính điểm trung bình với điểm(1 đến 10) tính theo hệ số(1; 1.5 ; 2; 2.5 ; 3)
def diem_trung_binh():
    so_luong_mon=int(input("Nhập số môn học: "))
    tong_diem=0
    tong_he_so=0
    he_so_hop_le=[1,1.5, 2, 2.5, 3]
    for i in range(so_luong_mon):
        while True:
            diem=float(input(f"Nhập số điểm môn học{i+1}: "))
            if 0<=diem<=10:
                break
            print("Điểm không hợp lệ, vui lòng nhập lại")
        while True:    
            he_so=float(input(f"Nhập hệ số môn{i+1}: (1, 1.5, 2, 2.5, 3 ): "))
            if he_so in he_so_hop_le:
                break
            print("Hệ số không hợp lệ")
        tong_diem += diem * he_so
        tong_he_so += he_so

    diem_trung_binh = tong_diem / tong_he_so

    print("Tổng số môn học:", so_luong_mon)
    print("Tổng hệ số:", tong_he_so)
    print(f"Điểm trung bình môn: {diem_trung_binh:.2f}")




# MENU
def menu():
    while True:
        print(' '*25,'|','-'*50,'|')
        print(' '*25,'|','*'*50,'|')
        print(' '*25,'|','{:*^50} |'.format("Chuong trinh hoc thong minh"))
        print(' '*25,'|','*'*50,'|')
        print(' '*25,'|','-'*50,'|')
        print()
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','{:*^90} |'.format("MENU"))
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','{:<90} |'.format("Xin vui long chon(1 đến 6):"))
        print(' '*5,'|','{:<90} |'.format("    1. Xem lịch"))
        print(' '*5,'|','{:<90} |'.format("    2. Tính luong"))
        print(' '*5,'|','{:<90} |'.format("    3. Xem luong"))
        print(' '*5,'|','{:<90} |'.format("    4. Xem thong tin nhan vien"))
        print(' '*5,'|','{:<90} |'.format("    5. Tinh diem hoc sinh"))
        print(' '*5,'|','{:<90} |'.format("    6. Thoat chuong trinh"))
        print(' '*5,'|',' '*90,'|')
        print(' '*5,'|',' '*90,'|')
        print(' '*5,'|','_'*90,'|')
        print(' '*5,'*'*93)

            
        chon = input(" Hãy nhập lựa chọn của bạn( từ 1 đến 6): ")
    
        if chon == "1":
            xem_lich()
            
        elif chon == "2":
                tinh_luong()
        elif chon == "3":
                ds_thu_tu_luong()
        elif chon == "4":
                xu_li_ten()
        elif chon == "5":
                diem_trung_binh()
        elif chon == "6":

                break 
        else:
                print("Lựa chọn không hợp lệ!")

        input("Nhấn enter để quay lại")

menu()

