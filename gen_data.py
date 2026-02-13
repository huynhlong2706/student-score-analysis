import pandas as pd

# Tạo dữ liệu mẫu giống bài học
data = {
    # Tên cột BẮT BUỘC phải là 'Điểm số' (đúng từng chữ cái và dấu)
    "Điểm số": [
        95, 85, 76, 92, 45,    # 90-100, 80-89, ...
        60, 55, 88, 72, 30,    # Rải rác các mức điểm
        98, 82, 65, 50, 78,
        100, 40, 85, 90, 68
    ]
}

# Tạo DataFrame
df = pd.DataFrame(data)

# Xuất ra file Excel
file_name = "score.xlsx"
df.to_excel(file_name, index=False)

print(f"✅ Đã tạo xong file '{file_name}'! Bạn hãy quay lại chạy app.")