# Phân tích và Đề xuất giải pháp
# Phân tích Input/Output
# Input
# Hệ thống nhận 3 dữ liệu đầu vào từ điều dưỡng:
# Biến	        Ý nghĩa	                Kiểu dữ liệu	Điều kiện hợp lệ
# age	            Tuổi bệnh nhân	        int	            >= 0
# blood_pressure	Huyết áp tâm thu (mmHg)	int	            >= 0
# blood_sugar	    Đường huyết (mg/dL)	    int	            >= 0
# Output
# Kết quả hệ thống trả về là chuỗi thông báo:
# "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# -> Khi bệnh nhân đạt tất cả tiêu chí
# "TỪ CHỐI PHẪU THUẬT"
# -> Khi bệnh nhân không đạt ít nhất một tiêu chí
# "Dữ liệu nhập vào không hợp lệ"
# -> Khi có dữ liệu âm hoặc nhập sai kiểu dữ liệu
# Đề xuất 2 giải pháp
# Giải pháp 1:Gộp điều kiện (Flat Logic)
# Dùng một biểu thức if lớn với toán tử and
# Ví dụ:
# if age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
# Ưu điểm
# Ngắn gọn
# Dễ viết
# Ít dòng code
# Nhược điểm
# Khó mở rộng
# Chỉ trả về kết quả chung, khó biết bệnh nhân trượt tiêu chí nào
# Trải nghiệm người dùng chưa tốt
# Giải pháp 2: Điều kiện lồng nhau (Nested If)
# Kiểm tra từng điều kiện theo thứ tự
# Ví dụ:
# if age < 75:
#     if 90 <= blood_pressure <= 140:
#         if blood_sugar < 150:
# Ưu điểm
# Kiểm tra từng bước rõ ràng
# Dễ báo lỗi chi tiết
# Phù hợp nghiệp vụ y khoa vì điều dưỡng biết bệnh nhân không đạt ở đâu
# Nhược điểm
# Code dài hơn
# Nhiều cấp thụt lề hơn
# Bảng so sánh hai giải pháp
# Tiêu chí	                            Flat Logic	        Nested If
# Độ ngắn gọn của code	                Rất ngắn	        Dài hơn
# Dễ đọc	                            Dễ với bài nhỏ	    Rõ luồng kiểm tra hơn
# Thụt lề	                            Ít	                Nhiều
# Dễ bảo trì	                        Trung bình	        Tốt
# Báo lỗi chi tiết	                    Khó	                Rất tốt
# Trải nghiệm người dùng	            Chung chung	        Rõ ràng
# Giá trị trong môi trường y khoa	    Trung bình	        Cao
# Chốt lựa chọn
# Chọn: Giải pháp 2: Nested If
# Lý do
# Trong môi trường bệnh viện:
# Tính chính xác quan trọng hơn việc code ngắn
# Điều dưỡng cần biết bệnh nhân bị loại vì tiêu chí nào:
# tuổi
# huyết áp
# đường huyết
# Nested If giúp kiểm tra tuần tự và trả thông báo cụ thể
# Trade-off
# Được:
# Dễ bảo trì
# Dễ mở rộng
# Phản hồi rõ ràng cho nhân viên y tế
# Đổi lại:
# Code dài hơn
# Nhiều mức thụt lề
# Nhưng với nghiệp vụ y khoa thì đây là lựa chọn phù hợp

age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp thu: "))
blood_sugar = int(input("Nhập đường huyết: "))
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
elif age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else :
    print("TỪ CHỐI PHẪU THUẬT")