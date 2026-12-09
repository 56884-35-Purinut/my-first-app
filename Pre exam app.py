import streamlit as st
from pathlib import Path
from pypdf import PdfReader

# ตั้งค่าหน้าเว็บไซต์
st.set_page_config(
    page_title="คลังสรุปบทเรียน",
    page_icon="📚",
    layout="wide"

# CSS ตกแต่งเว็บไซต์
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FC;
}
.title {
    text-align: center;
    color: #435B8C;
    font-size: 36px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #78849B;
    font-size: 16px;
}
.stButton button {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ส่วนหัวเว็บไซต์
st.markdown(
    '<div class="title">📚 คลังสรุปบทเรียน</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">แหล่งรวมเนื้อหาสรุปสำหรับนักเรียนมัธยมปลาย</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# เลือกระดับชั้น
st.subheader("🎓 เลือกระดับชั้นที่กำลังศึกษา")

grade = st.selectbox(
    "เลือกระดับชั้น",
    ["กรุณาเลือกชั้นเรียน", "มัธยมศึกษาปีที่ 4",
     "มัธยมศึกษาปีที่ 5", "มัธยมศึกษาปีที่ 6"]
)

# กำหนดโฟลเดอร์
folders = {
    "มัธยมศึกษาปีที่ 4": "ม.4",
    "มัธยมศึกษาปีที่ 5": "ม.5",
    "มัธยมศึกษาปีที่ 6": "ม.6"
}

if grade != "กรุณาเลือกชั้นเรียน":

    st.success(f"กำลังแสดงเนื้อหาของ {grade}")

    folder = Path("summaries") / folders[grade]
    folder.mkdir(parents=True, exist_ok=True)

    # ค้นหาไฟล์
    files = sorted(
        [f for f in folder.iterdir()
         if f.suffix.lower() in [".pdf", ".txt", ".md"]]
    )

    st.subheader("📂 ไฟล์สรุปบทเรียน")

    if files:
        selected = st.selectbox(
            "เลือกไฟล์ที่ต้องการอ่าน",
            files,
            format_func=lambda x: x.stem
        )

        st.divider()
        st.subheader("📖 เนื้อหาบทเรียน")

        if selected.suffix.lower() == ".pdf":
            pdf = PdfReader(str(selected))

            for i, page in enumerate(pdf.pages):
                st.markdown(f"### หน้า {i+1}")
                st.write(
                    page.extract_text() or "ไม่พบข้อความในหน้านี้"
                )

        else:
            content = selected.read_text(encoding="utf-8")
            st.markdown(content)

    else:
        st.info("ยังไม่มีไฟล์สรุปบทเรียนในระดับชั้นนี้")

else:
    st.info("กรุณาเลือกระดับชั้นเพื่อเริ่มต้นใช้งาน")

st.divider()

st.markdown(
    "<center>📚 Learning Library | คลังความรู้สำหรับนักเรียน</center>",
    unsafe_allow_html=True
)
