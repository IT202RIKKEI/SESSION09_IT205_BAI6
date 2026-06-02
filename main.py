branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 


while True:
    try:
        user_choice = int(input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """))

        if user_choice < 1 or user_choice > 4:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-4!")
            continue

        match user_choice:

            case 1:
                print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
                print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<12} | {'Trạng Thái'}")
                print("-" * 60)
                
                # duyệt qua
                for index in range(len(branch_names)):
                    status = "Đạt" if target_achieved[index] else "Không đạt"
                    
                    print(
                    f"{branch_names[index]:<25} | "
                    f"{daily_revenues[index]:<12} | "
                    f"{status}"
                    )
                
                print("-" * 60)
                # tổng doanh thu toàn vùng
                print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues):,} VND")

            case 2:
                # tìm ra chi nhánh có doanh thu max và min
                max_branch_revenue = ""
                min_branch_revenue = ""
                for index in range(len(branch_names)):
                    
                    if daily_revenues[index] == max(daily_revenues):
                        max_branch_revenue += branch_names[index]
                    elif daily_revenues[index] == min(daily_revenues):
                        min_branch_revenue += branch_names[index]
                
                print("=== THỐNG KÊ CHI NHÁNH CAO NHẤT / THẤP NHẤT ===")
                print(f"Cơ sở có doanh thu cao nhất là: {max_branch_revenue} ({max(daily_revenues)} VND)")
                print(f"Cơ sở có doanh thu thấo nhất là: {min_branch_revenue} ({min(daily_revenues)} VND)")

            case 3:
                failed_branches = []
                print("=== DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU ===")
                
                for index in range(len(branch_names)):
                    if target_achieved[index] == False:
                        failed_branches.append(branch_names[index])

                
                print(failed_branches)
            case 4:
                print("Thoát chương trình thành công!")
                break

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
