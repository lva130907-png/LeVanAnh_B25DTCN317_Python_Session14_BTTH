grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{"Mã SV" :<5} | {"Tên Học Sinh" :<20}  | {'Điểm Toán' :<10} | {"Điểm Anh" :<10} | {'ĐTB' :<10}")
    print("-" * 70)
    for student in book:
        math = student["info"][0]
        english = student["info"][1]
        dtb = (math + english) / 2
        print(f"{student['id']:<5}  | {student['name']:<20} | {math:<10} | {english:<10} | {dtb :<10}")
    print("-" * 70)

def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ")
        
        id_exists = False
        for student in book:
            if student["id"] == student_id:
                id_exists = True
                
        if id_exists:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break
            
    name = input("Nhập tên học sinh: ")
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))

    new_student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")

def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ")
    
    for student in book:
        if student["id"] == student_id:
            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))
            
            student["info"] = (new_math, new_english)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return
            
    print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")

def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ")
    
    for student in book:
        if student["id"] == student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            return
            
    print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ")
        
        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
        elif choice == "3":
            update_scores(grade_book)
        elif choice == "4":
            delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")

main()