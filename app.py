import streamlit as st
from gemini_logic import generate_rnb_lyric

# --- 1. หน้าตาเว็บ (Styling) ---
st.set_page_config(page_title="R&B Sudo Studio", page_icon="🎤", layout="centered")

# Custom CSS
css = """
<style>
/* เปลี่ยนสีพื้นหลังของหน้า */
body {
    background-color: #f0f2f6;
}

/* หัวข้อใหญ่ */
.custom-title {
    font-size: 42px;
    font-weight: bold;
    text-align: center;
    color: #0b3d91;
    margin-top: 20px;
}

/* กล่องเนื้อหา */
.custom-box {
    border: 2px solid #0b3d91;
    border-radius: 10px;
    padding: 15px;
    background-color: white;
    margin: 15px 0;
}

/* ปุ่มสวยๆ */
button.custom-btn {
    background-color: #0b3d91;
    color: white;
    padding: 10px 16px;
    border-radius: 5px;
    font-size: 16px;
    cursor: pointer;
}
</style>
"""

# Inject CSS to the page
st.markdown(css, unsafe_allow_html=True)

# Custom HTML title
st.markdown('<div class="custom-title">🚀 Welcome to My Streamlit App</div>', unsafe_allow_html=True)

# Content box
st.markdown('<div class="custom-box">', unsafe_allow_html=True)
st.write("นี่คือกล่องเนื้อหาสำหรับแสดงข้อมูลหรือคำอธิบายต่างๆ.")
st.write("คุณสามารถเปลี่ยนข้อความด้านในให้เป็นเนื้อหาของคุณเองได้")
st.markdown('</div>', unsafe_allow_html=True)

# Stylish button
st.markdown('<button class="custom-btn">Click Me!</button>', unsafe_allow_html=True)

# --- 2. ส่วนแสดงผล (UI) ---
st.title("🎙️ R&B Sudo Studio")
st.write("ป้อนธีมเพลงที่คุณต้องการ แล้วปล่อยให้ Gemini จัดการตามกฎ 0 0 0 0")

col1, col2 = st.columns([2, 1])
with col1:
    theme = st.text_input("หัวข้อเพลง (Theme)", "ความสัมพันธ์ที่เป็น Error")
with col2:
    vowel = st.selectbox("เสียงสัมผัส", ["สระอา", "สระไอ", "สระอับ", "สระอาย", "สระออน"])

if st.button("✨ GENERATE LYRICS"):
    with st.spinner("AI กำลังเรียบเรียงคำคล้องจอง..."):
        try:
            # เรียกใช้ Logic จากไฟล์ gemini_logic.py
            lyric_result = generate_rnb_lyric(theme, vowel)
            
            st.markdown("### 📝 Your Masterpiece")
            st.code(lyric_result, language="text")
            
            # --- 3. ฟีเจอร์ดาวน์โหลด (Export) ---
            st.download_button(
                label="💾 Download Lyrics (.txt)",
                data=lyric_result,
                file_name="rnb_lyrics.txt",
                mime="text/plain"
            )
            
        except Exception as e:
            st.error(f"Error: {e}")

st.divider()
st.caption("Developed by Python Writer AI | Powered by Gemini 1.5 Flash")