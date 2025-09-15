# =================================================================================================
# Tên tệp: einstein_calculator.py
# Mô tả:    Tập lệnh này tính toán năng lượng (E) dựa trên khối lượng (m) bằng cách sử dụng công thức E=mc^2 của Einstein.
#           Tốc độ ánh sáng (c) là một hằng số.
# Tác giả:  Tên của bạn (hoặc để trống)
# Ngày:     24 tháng 8 năm 2025
# =================================================================================================

# Hằng số
# Tốc độ ánh sáng (c) tính bằng mét trên giây (m/s).
# Giá trị xấp xỉ là 299,792,458 m/s.
TOC_DO_ANH_SANG = 299792458  

def tinh_nang_luong(khoi_luong):
    """
    Tính toán năng lượng từ khối lượng bằng cách sử dụng công thức E = mc^2.

    Tham số:
        khoi_luong (số thực hoặc số nguyên): Khối lượng của vật tính bằng kilogam (kg).

    Trả về:
        số thực: Năng lượng tương đương tính bằng Jun (J).
    """
    # Kiểm tra xem khối lượng có phải là một số dương không
    if khoi_luong < 0:
        print("Lỗi: Khối lượng phải là một số dương.")
        return None  # Trả về None nếu khối lượng không hợp lệ

    # Tính toán năng lượng bằng công thức E = mc^2
    nang_luong = khoi_luong * (TOC_DO_ANH_SANG ** 2)
    return nang_luong

def chinh():
    """
    Hàm chính để chạy chương trình tính toán năng lượng.
    """
    print("--- Máy tính phương trình nổi tiếng của Einstein: E = mc^2 ---")
    print("Công thức: Năng lượng (J) = Khối lượng (kg) * (tốc độ ánh sáng)^2")
    
    # Lấy khối lượng từ người dùng nhập vào
    try:
        khoi_luong_dau_vao = float(input("Nhập khối lượng của vật (tính bằng kilogam - kg): "))
    except ValueError:
        print("Lỗi: Đầu vào không hợp lệ. Vui lòng nhập một số.")
        return

    # Tính toán và hiển thị kết quả
    ket_qua_nang_luong = tinh_nang_luong(khoi_luong_dau_vao)
    
    if ket_qua_nang_luong is not None:
        # Sử dụng f-string để định dạng đầu ra
        print(f"\nKhối lượng {khoi_luong_dau_vao} kg tương đương với một năng lượng khổng lồ:")
        # Hiển thị kết quả dưới dạng ký hiệu khoa học để dễ đọc
        print(f"Năng lượng: {ket_qua_nang_luong:.3e} Jun (J)")
        # Bạn cũng có thể hiển thị dưới dạng số thông thường nếu muốn
        # print(f"Năng lượng: {ket_qua_nang_luong:.2f} Jun (J)")

# Điểm khởi đầu của tập lệnh
if __name__ == "__main__":
    chinh()