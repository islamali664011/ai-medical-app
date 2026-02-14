import streamlit as st
from google_ai import analyze_symptoms

st.set_page_config(
    page_title="AI Medical Helper",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 AI Medical Helper")
st.write("اكتب وصف الأعراض (حد أقصى 200 كلمة)")

user_input = st.text_area(
    "اكتب الأعراض هنا:",
    max_chars=1200,
    height=200
)

if st.button("تحليل"):

    if user_input.strip() == "":
        st.warning("من فضلك اكتب الأعراض أولا")
    else:
        with st.spinner("جاري التحليل..."):
            result = analyze_symptoms(user_input)

        st.success("تم التحليل")
        st.write(result)
