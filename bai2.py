# PHÂN TÍCH LỖI
# câu 1: transaction.strip() không đổi trực tiếp chuỗi gốc
# vì String trong Python là bất biến
# strip() chỉ trả về chuỗi mới nên phải gán lại

# câu 2: chuỗi giao dịch được phân tách bằng ký tự "|"

# câu 3: transaction.split("-") là sai
# vì dấu "-" hỉ nằm trong mã khóa học PYTHON-01
# không phải dấu phân tách dữ liệu chính

# câu 4: Khi split("|"), dữ liệu trong parts bị lệch
# ['   nguyEN vAn a | PYTHON', '01 | 15000000 | paid   ']
# nên không đủ 4 phần tử để lấy dữ liệu

# câu 5: Sau khi split("|"), mỗi phần vẫn còn khoảng trắng
# nên cần strip() từng phần để làm sạch dữ liệu

# câu 6: amount ban đầu là String
# cần chuyển sang int để format dấu phẩy tiền tệ

# SỬA LỖI
transaction = "   nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()
formatted_amount = f"{amount:,}"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount, "VND")
print("Trạng thái:", status)

