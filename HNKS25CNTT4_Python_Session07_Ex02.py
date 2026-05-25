# code gốc
# transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# transaction.strip()

# parts = transaction.split("-")

# student_name = parts[0].title()
# course_code = parts[1]
# amount = parts[2]
# status = parts[3].upper()

# print("Học viên:", student_name)
# print("Khóa học:", course_code)
# print("Số tiền:", amount, "VND")
# print("Trạng thái:", status)

# Phân tích lỗi:
# transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu do tính bất biến của string, sau khi tạo ko thể thay đổi giá trị đc, trừ khi gán lại biến
# Chuỗi giao dịch thực tế được phân tách bằng ký tự "|"
# transaction.split("-") là sai vì trong chuỗi có dấu "-" duy nhất ở chữ PYTHON-01
# Sau khi tách bằng sai delimiter, dữ liệu trong parts chỉ có part[0] = "  nguyEN vAn a | PYTHON" và parts[1] = "01 | 15000000 | paid  "
# Cần .strip() lại từng phần sau khi split() vì khi sửa lại thành transaction.split("|"), các phần tử vẫn sẽ bị dính các khoảng trắng thừa ở hai đầu do chuỗi gốc có dạng " | "
# Cần chuyển amount từ chuỗi sang số trước khi định dạng tiền cho ng đọc dễ hiểu và còn dễ nhìn

# Sửa
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {amount:,} VND")
print("Trạng thái:", status)
