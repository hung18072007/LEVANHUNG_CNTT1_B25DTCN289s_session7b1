""" 
Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
Trong Python, một khi chuỗi đã được tạo ra, nội dung của nó không thể bị sửa đổi.
Khi bạn gọi student_name.strip(), Python sẽ tạo ra một vùng bộ nhớ mới để chứa chuỗi đã cắt khoảng trắng và trả chuỗi mới đó về.
 Biến student_name cũ vẫn trỏ vào vùng bộ nhớ ban đầu (vẫn còn khoảng trắng).
 Do bạn không hứng lấy giá trị trả về này, chuỗi đã chuẩn hóa lập tức bị "rơi vào quên lãng".

Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A"?
Tương tự như trên, student_name.title() tạo ra một chuỗi mới đã viết hoa chữ cái đầu, nhưng nó không hề tác động đến giá trị của biến student_name. Hơn nữa, ở dòng trước đó, lệnh .strip() không được gán lại nên dữ liệu thô ban đầu vẫn còn nguyên khoảng trắng thừa.

Vì sao student_code.upper() không chuyển thành chữ hoa?
Phương thức .upper() chỉ trả về một bản sao viết hoa của chuỗi. Do không có phép gán (=), biến student_code vẫn giữ nguyên giá trị chữ thường và khoảng trắng ban đầu.

Vì sao email.lower() không chuyển thành chữ thường?
Tương tự các trường hợp trên, kết quả chuyển đổi chữ thường từ .lower() đã bị lãng phí vì không được lưu trữ lại vào biến.

"""
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)
