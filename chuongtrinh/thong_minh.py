# Xem lịch
def xem_lich(thang):
    if thang in (1,3,5,7,8,10,12):
        thang = 31
    elif thang in (4,6,9,11):
        thang = 30
    elif thang == 2:
        nam = int(input("Nhập năm: "))
        if (nam %4==0 and nam%100!=0) or (nam %400==0):
            thang = 29
        else:
            thang = 28
    return thang

# Tính lương

def tinh_luong(sogio,luong):
    if (sogio > 40):
        sotien = (40*luong)+(sogio-40)*luong*1.5
    else:
        sotien = sogio*luong
    return sotien

# Xem lương theo thứ tự tăng dần

def ds_thu_tu_luong(list):
    for i in range(len(list)-1):
        for j in range(i+1,len(list)):
            if list[i]>list[j]:
                a=list[i]
                list[i]=list[j]
                list[j]=a
    return list

# Xem thông tin nhân viên

def xu_li_ten(ten):
    ten=ten.title()
    tach = ten.split()
    hotenlot = " ".join(tach[:-1])
    tenchinh = tach[-1]

    print("Họ và tên lót của nhân viên là:", hotenlot)
    print("Tên của nhân viên là:", tenchinh)
    print("Họ tên đầy đủ của nhân viên là:", ten)
# Tính điểm của học sinh

def diem_trung_binh(somonhoc):
    tongheso = 0
    tongdiem = 0
    for i in range(1,somonhoc+1):
        diem = float(input(f"Điểm môn học {i} (0 đến 10): "))
        while diem<0 or diem>10.0:
            diem = float(input(f"Điểm môn học {i} (0 đến 10): "))
        heso = float(input(f"Hệ số môn học {i}: (1, 1.5, 2, 2.5, 3) "))
        while heso not in [1,1.5,2,2.5,3]:
            heso = float(input(f"Hệ số môn học {i} (1, 1.5, 2, 2.5, 3): "))
        tongheso += heso
        tongdiem = tongdiem+(diem*heso)
    diemTB = tongdiem/tongheso
    print(f"Số môn học: {somonhoc}")
    print(f"Tổng số hệ số: {tongheso}")
    print(f"Điểm trung bình của {somonhoc} môn học: {diemTB:.2f}")

def menu():
    while True:
        print(' '*25,'|','{:*^50} |'.format("Chuong trinh hoc thong minh"))
        print(' '*25,'|','*'*50,'|')
        print(' '*25,'|','-'*50,'|')
        print()
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','{:*^90} |'.format("MENU"))
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','-'*90,'|')
        print(' '*5,'|','{:<90} |'.format("Xin vui long chon:"))
        print(' '*5,'|','{:<90} |'.format("    1. Xem lịch"))
        print(' '*5,'|','{:<90} |'.format("    2. Tính lương"))
        print(' '*5,'|','{:<90} |'.format("    3. Xem lương theo thứ tự tăng dần"))
        print(' '*5,'|','{:<90} |'.format("    4. Xem thông tin nhân viên"))
        print(' '*5,'|','{:<90} |'.format("    5. Tính điểm trung bình học sinh"))
        print(' '*5,'|','{:<90} |'.format("    6. Thoát chương trình"))
        print(' '*5,'|',' '*90,'|')
        print(' '*5,'|',' '*90,'|')
        print(' '*5,'|','_'*90,'|')
        print(' '*5,'*'*93)
            
        chon = int(input("Xin vui lòng chọn(từ 1 đến 6): "))
        while (chon < 1) or (chon > 6):
            chon = int(input("Xin vui lòng chọn(từ 1 đến 6): "))
        if chon == 1:
            thang = int(input("Nhập tháng: "))
            while (thang<1) or (thang>12):
                thang = int(input("Nhập tháng: "))
            songay = xem_lich(thang)
            print(f"Tháng {thang} có {songay} ngày")
        elif chon == 2:
            gio = float(input("Nhập số giờ làm: "))
            while (gio<=0):
                gio = float(input("Nhập số giờ làm: "))
            luong = float(input("Nhập tiền lương trong một giờ: "))
            while (luong<=0):
                luong = float(input("Nhập tiền lương trong một giờ: "))
            sotien = tinh_luong(gio,luong)
            print(f"Số tiền lương là: {sotien}")
        elif chon == 3:
            sl = int(input("Nhập số lượng nhân viên: "))
            ds = []
            for i in range(sl):
                tienluong = float(input("Nhập tiền lương: "))
                while (tienluong<=0):
                    tienluong = float(input("Nhập tiền lương: "))
                ds.append(tienluong)
            danhsach = ds_thu_tu_luong(ds)
            print(f"Danh sách lương theo thứ tự tăng dần là: {danhsach}")
        elif chon == 4:
            ten=input("Nhập họ tên nhân viên: ").strip()
            tennhanvien = xu_li_ten(ten)
        elif chon == 5:
            somon = int(input("Tổng số môn học cần tính ĐTB: "))
            diem_trung_binh(somon)
        elif chon == 6:
            print("Bạn đã thoát khỏi chương trình")
            break
        
        


menu()
