# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa tên bệnh: Gán lại giá trị sau khi xóa khoảng trắng và viết hoa chữ cái đầu
    formatted_diagnosis = raw_diagnosis.strip().title()
    
    # Thêm nguyên vẹn chuỗi chẩn đoán đã chuẩn hóa vào danh sách bệnh án
    current_list.append(formatted_diagnosis)
    
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# Hiển thị kết quả
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)