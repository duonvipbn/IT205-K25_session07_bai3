"""
Phan tich
Input / Output
Input: Chuỗi dữ liệu raw_data và mã ID do người dùng nhập.

Output: Báo cáo nhân sự và kết quả tìm kiếm hiển thị dạng text không dấu.

Giai phap va Thuat toan
Tách nhân viên bằng .split("|"), tách thông tin bằng .split(";").

Chuẩn hóa: ID/Phòng ban dùng .upper(), Họ tên dùng .title(), xóa khoảng trắng bằng .strip().

Số điện thoại: Xóa "-" bằng .replace(). Dùng .isdigit() kiểm tra: đúng thì cắt chuỗi che số "******" + phone[6:], sai thì báo "Invalid Format".



"""

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("HE THONG QUAN LY NHAN SU")
    print("1. Hien thi chuoi du lieu goc")
    print("2. Chuan hoa du lieu va in bao cao")
    print("3. Tim kiem nhan vien theo ma ID")
    print("4. Thoat chuong trinh")

    

    choice = int(input("Nhap lua chon cua ban (1-4): "))
        
    if choice < 1 or choice > 4:
        print("Lua chon khong hop le, vui long nhap lai!\n")
        continue
        
    if choice == 1:
        print("Du lieu goc:", raw_data)
        
    elif choice == 2:
        employees = raw_data.split("|")
        for emp in employees:
            parts = emp.split(";")
            if len(parts) < 4: 
                continue
            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()
            phone = parts[2].strip().replace("-", "")
            dept = parts[3].strip().upper()
            
            if phone.isdigit():
                phone = "******" + phone[6:]
            else:
                phone = "Invalid Format"
                
            print(emp_id, "-", name, "-", phone, "-", dept)
            
    elif choice == 3:
        search_id = input("Nhap ma nhan vien can tim: ").strip().upper()
        employees = raw_data.split("|")
        found = False
        
        for emp in employees:
            parts = emp.split(";")
            if len(parts) < 4: 
                continue
            emp_id = parts[0].strip().upper()
            
            if emp_id == search_id:
                name = parts[1].strip().title()
                phone = parts[2].strip().replace("-", "")
                dept = parts[3].strip().upper()
                
                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"
                    
                print("Thong tin nhan vien:")
                print("ID:", emp_id)
                print("Ho ten:", name)
                print("SDT:", phone)
                print("Phong ban:", dept)
                found = True
                break
                
        if not found:
            print("Khong tim thay nhan vien")
            
    elif choice == 4:
        print("Thoat chuong trinh")
        break