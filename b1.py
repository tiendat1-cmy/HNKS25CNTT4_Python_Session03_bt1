print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

# Khởi tạo chiếc hộp dựng tổng tiền
 total_budget = 0

print ("Đang xử lý nhân viên số", employee_number)
# Nhập mức Lương
salary = int(input(" Nhập mức Lương (VNĐ): "))

# Thực hiện thao tác cộng dồn tiền vào chiếc hộp
total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("= KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUAN BỊ LÀ:", total_budget, "VNĐ")


# lỗi logic này là do khởi tạo biến ngay trong vòng lặp 
# nên là mỗi khi nó chạy nhân viên thì sẽ được lại khai bao mới do đó nó lấy kết quả của nhân viên cuối cùng 
# chứ ko phải mức lương tổng của 3 nhân viên 
#  sửa lại 
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

total_budget = 0 


for employee_number in range(1, 4):
    print(f"\nĐang xử lý nhân viên số {employee_number}")
    
   
    salary = int(input("Nhập mức Lương (VNĐ): "))
    total_budget += salary 
print("\n" + "="*35)
print(f"KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget:,.0f} VNĐ")
