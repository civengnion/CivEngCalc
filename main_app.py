from PIL import Image
import streamlit as st
import base64
import os

# إعداد اسم الموقع 
fav_icon = Image.open("assets/logo.png")
st.set_page_config(page_title="CivEngCalc", page_icon=fav_icon, layout="wide")

# دالة تحميل الـ CSS
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name, encoding="utf-8") as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("style.css")

# --- العنوان العلوي CivEngCalc ---
st.markdown("""
    <div class="main-title-container">
        <div class="main-title-box">
            <h1 class="main-title-text">CivEngCalc</h1>
        </div>
    </div>
""", unsafe_allow_html=True)

def label_frame(text):
    return f'<div class="slider-label-frame"><p class="slider-label-text">{text}</p></div>'

def get_base64_img(img_name):
    img_path = os.path.join("assets", img_name)
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

# --- المدخلات ---
col_l, col_w, col_t = st.columns(3, gap="large")
with col_l:
    st.markdown(label_frame("Length (m)"), unsafe_allow_html=True)
    L = st.slider("L", 1.0, 100.0, 40.0, step=0.5, key="l_slider")
with col_w:
    st.markdown(label_frame("Width (m)"), unsafe_allow_html=True)
    W = st.slider("W", 1.0, 50.0, 12.0, step=0.5, key="w_slider")
with col_t:
    st.markdown(label_frame("Thickness (m)"), unsafe_allow_html=True)
    T = st.slider("T", 0.05, 2.0, 0.5, step=0.05, key="t_slider")

st.markdown(label_frame("Waste Factor (%)"), unsafe_allow_html=True)
waste = st.select_slider("WF", options=[0, 5, 10, 15, 20], value=10)

# --- الحسابات ---
total_vol = (L * W * T) * (1 + waste/100)
cement_bags = int((total_vol * 350) / 50)
sand_vol = round(total_vol * 0.4, 2)
gravel_vol = round(total_vol * 0.8, 2)

# --- دالة رسم البطاقة (تم التعديل لتكون دائرية عبر CSS) ---
def draw_result_card(col, name, val, unit, grad_class, img_name):
    img_b64 = get_base64_img(img_name)
    # ملاحظة: أزلنا العرض من هنا ليتحكم الـ CSS بالصورة ويجعلها دائرية بالكامل
    img_tag = f'<img src="data:image/png;base64,{img_b64}">' if img_b64 else f'<h2 style="color:white; margin-top:20px;">{name}</h2>'
    
    with col:
        st.markdown(f"""
            <div class="mega-arch-card {grad_class}">
                <div class="name-frame">{name}</div>
                <div class="mega-circle">{img_tag}</div>
                <div class="static-result-box">
                    <div class="result-value">{val}<span class="unit-text">{unit}</span></div>
                </div>
            </div>
        """, unsafe_allow_html=True)

# --- عرض النتائج ---
st.markdown('<div style="margin-top:50px;"></div>', unsafe_allow_html=True)
res_cols = st.columns(4)

draw_result_card(res_cols[0], "CEMENT", cement_bags, "BAGS", "bg-grad-cement", "CEMENT.png")
draw_result_card(res_cols[1], "SAND", sand_vol, "m³", "bg-grad-sand", "SAND.png")
draw_result_card(res_cols[2], "GRAVEL", gravel_vol, "m³", "bg-grad-gravel", "GRAVEL.png")
draw_result_card(res_cols[3], "CONCRETE", round(total_vol, 2), "m³", "bg-grad-concrete", "CONCRETE.png")
