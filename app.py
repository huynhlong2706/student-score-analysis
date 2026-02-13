import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import io 
from PIL import Image

st.title("Phân tích dữ liệu điểm số học sinh")
uploaded_file = st.file_uploader("Chọn file Excel (có cột ‘Điểm số’)", type=["xlsx"])

def calculate_average(scores):
    return np.mean(scores)

def percentage_distribution(scores):
    bins = {"90-100": 0, "80-89": 0, "70-79": 0, "60-69": 0, "<60": 0}
    
    for score in scores:
        if score >= 90:
            bins["90-100"] += 1
        elif score >= 80:
            bins["80-89"] += 1
        elif score >= 70:
            bins["70-79"] += 1
        elif score >= 60:
            bins["60-69"] += 1
        else:
            bins["<60"] += 1
    return bins

if uploaded_file is not None:
    try:
        df = pd.read_excel(uploaded_file)
        
        if "Điểm số" in df.columns:
            scores = df["Điểm số"].dropna().astype(float).tolist()
            
            st.write("Tổng số học sinh:", len(scores))
            st.write("Điểm trung bình:", round(calculate_average(scores), 2))

            dist = percentage_distribution(scores)
            labels = list(dist.keys())
            values = list(dist.values())

            fig, ax = plt.subplots(figsize=(3, 3))
            ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
            ax.axis('equal')
            
            buf = io.BytesIO()
            fig.savefig(buf, format='png', dpi=300)
            buf.seek(0)
            image = Image.open(buf)

            st.write("---") 
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.image(image, width=300, caption="Biểu đồ phân bố điểm số")
        else:
            st.error("File Excel thiếu cột 'Điểm số'. Vui lòng kiểm tra lại file!")
            
    except Exception as e:
        st.error(f"Có lỗi khi đọc file: {e}")