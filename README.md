# 📊 Student Score Analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

**Project 1 - AIO2025 Module 1**

*Ứng dụng Web phân tích và trực quan hóa điểm số học sinh từ file Excel*

[Demo](#-demo-ứng-dụng) • [Tính năng](#-tính-năng-chính) • [Cài đặt](#️-hướng-dẫn-cài-đặt--chạy) • [Đóng góp](#-đóng-góp)

---

## 📸 Demo Ứng dụng

![App Screenshot](streamlit.png)

---

## ✨ Tính năng Chính

### 📂 Upload & Xử lý Dữ liệu
- Hỗ trợ tải lên file Excel (`.xlsx`) với giao diện drag-and-drop
- Kiểm tra tự động định dạng file và cấu trúc dữ liệu
- Xử lý lỗi thông minh với thông báo chi tiết

### 🧮 Phân tích Thống kê
- Tính toán tổng số học sinh
- Điểm trung bình tự động
- Phân loại học lực theo nhóm điểm

### 📊 Trực quan hóa Dữ liệu
- **Biểu đồ tròn (Pie Chart)** hiển thị tỉ lệ phân bố điểm
- Phân nhóm điểm: 90-100, 80-89, 70-79, 60-69, <60
- Hiển thị độ phân giải cao (High DPI) cho hình ảnh sắc nét

---

## 🛠️ Công nghệ Sử dụng

| Công nghệ | Mục đích |
|-----------|----------|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | Ngôn ngữ lập trình chính |
| ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | Framework xây dựng web app |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) | Xử lý và phân tích dữ liệu |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) | Tính toán số học |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=flat) | Trực quan hóa dữ liệu |
| ![OpenPyXL](https://img.shields.io/badge/OpenPyXL-green?style=flat) | Đọc/Ghi file Excel |

---

## ⚙️ Hướng dẫn Cài đặt & Chạy

### 📋 Yêu cầu hệ thống
- Python 3.10 trở lên
- pip (Python package manager)
- Git

### 🚀 Các bước thực hiện

#### 1️⃣ Clone dự án về máy
```bash
git clone https://github.com/huynhlong2706/student-score-analysis.git
cd student-score-analysis
```

#### 2️⃣ Tạo môi trường ảo (Virtual Environment)

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**MacOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3️⃣ Cài đặt thư viện
```bash
pip install -r requirements.txt
```

#### 4️⃣ Chạy ứng dụng
```bash
streamlit run app.py
```

> 🌐 Ứng dụng sẽ tự động mở tại: **http://localhost:8501**

---

## 📝 Cấu trúc Dữ liệu Đầu vào

### ✅ Yêu cầu

- **Định dạng file:** `.xlsx`
- **Cột bắt buộc:** `Điểm số` (chữ Đ viết hoa, có dấu đầy đủ)

### 📄 Ví dụ mẫu

| STT | Họ và Tên | Điểm số |
|-----|-----------|---------|
| 1 | Nguyễn Văn A | 85 |
| 2 | Trần Thị B | 92 |
| 3 | Lê Văn C | 65 |

> 💡 **Tip:** Sử dụng file `score.xlsx` trong dự án để test ứng dụng

---

## 📂 Cấu trúc Thư mục Dự án
```
student-score-analysis/
│
├── 📄 app.py                  # Mã nguồn chính
├── 📄 requirements.txt        # Dependencies
├── 📄 create_data.py          # Script tạo dữ liệu mẫu
├── 📊 score.xlsx              # File dữ liệu mẫu
├── 📖 README.md               # Tài liệu dự án
├── 🖼️ streamlit.png           # Screenshot demo
└── 📁 venv/                   # Môi trường ảo (gitignored)
```

---

## 🤝 Đóng góp

Mọi đóng góp đều được hoan nghênh! 

### Quy trình đóng góp:

1. 🍴 Fork dự án
2. 🌿 Tạo nhánh tính năng: `git checkout -b feature/AmazingFeature`
3. 💾 Commit thay đổi: `git commit -m 'Add some AmazingFeature'`
4. 📤 Push lên nhánh: `git push origin feature/AmazingFeature`
5. 🔃 Tạo Pull Request

---

## 📞 Liên hệ

**Tác giả:** Bùi Huỳnh Long

[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:bhlong2706@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/huynhlong2706)

---

**Dự án được thực hiện trong khuôn khổ khóa học AI Engineer - AIO2025**

⭐ Nếu thấy dự án hữu ích, hãy cho một star nhé!