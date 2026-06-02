student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def find_student_by_id(records, student_id):
    for std in records:
        if std["student_id"].upper() == student_id.strip().upper():
            return std
    return None

def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, std in enumerate(records, start=1):
        avg = calculate_average(std)
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
            
        print(f"{i}. [{std['student_id']}] {std['name']:<15} | Toán: {std['math']:<4} | Lý: {std['physics']:<4} | Hóa: {std['chemistry']:<4} | ĐTB: {avg:<4.2f} - {rank}")
    print("---------------------------")

def update_student_score(records):
    search_id = input("Nhập mã sinh viên cần cập nhật: ").strip()
    student_found = find_student_by_id(records, search_id)
    
    if student_found is None:
        print(f"Không tìm thấy sinh viên mang mã {search_id.upper()} trong hệ thống!")
        return
        
    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    sub_choice = input("Lựa chọn của bạn: ").strip()
    
    if sub_choice == "1":
        field = "math"
        subject_name = "Toán"
    elif sub_choice == "2":
        field = "physics"
        subject_name = "Lý"
    elif sub_choice == "3":
        field = "chemistry"
        subject_name = "Hóa"
    else:
        print("Lựa chọn môn học không hợp lệ!")
        return

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))
            if new_score < 0 or new_score > 10:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
                continue
            break
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

    student_found[field] = new_score
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{student_found['name']}' thành {new_score}.")

def generate_report(records):
    total_students = len(records)
    if total_students == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    passed = 0
    failed = 0
    
    for std in records:
        if calculate_average(std) >= 5.0:
            passed += 1
        else:
            failed += 1
            
    passed_percent = (passed / total_students) * 100
    failed_percent = (failed / total_students) * 100
    
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed_percent:.2f}%)")
    print("----------------------")

def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    valedictorian = records[0]
    max_avg = calculate_average(valedictorian)
    
    for std in records[1:]:
        current_avg = calculate_average(std)
        if current_avg > max_avg:
            max_avg = current_avg
            valedictorian = std
            
    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

while True:
    print("""\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================""")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    print()
    
    if choice not in ["1", "2", "3", "4", "5"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    elif choice == "1":
        display_grades(student_records)
    elif choice == "2":
        update_student_score(student_records)
    elif choice == "3":
        generate_report(student_records)
    elif choice == "4":
        find_valedictorian(student_records)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

"""
1. Tóm tắt Thiết kế Hàm (Input/Output)calculate_average: 
Nhận dict sinh viên $\rightarrow$ Trả về float (Điểm trung bình Toán, Lý, Hóa).find_student_by_id: 
Nhận list sinh viên và str mã cần tìm $\rightarrow$ Trả về dict sinh viên (nếu thấy) hoặc None.display_grades: 
Nhận list sinh viên $\rightarrow$ Không trả về giá trị (Chỉ in bảng điểm và xếp loại học lực).update_student_score: 
Nhận list sinh viên $\rightarrow$ Không trả về giá trị (Chỉ bẫy lỗi nhập điểm và ghi đè môn học chọn).generate_report: 
Nhận list sinh viên $\rightarrow$ Không trả về giá trị (Chỉ thống kê số lượng và tỷ lệ % Đỗ/Trượt).find_valedictorian: 
Nhận list sinh viên $\rightarrow$ Không trả về giá trị (Chỉ tìm và vinh danh người có ĐTB cao nhất).

2. Đề xuất giải pháp (Lý do chia nhỏ hàm)Chia nhỏ hàm giúp tái sử dụng mã nguồn (dùng chung hàm tính điểm trung bình cho nhiều chức năng), dễ cô lập phạm vi để khoanh vùng sửa lỗi và giữ cấu trúc code sạch sẽ, dễ bảo trì.


"""