import streamlit as st
from model import analyze_resume

st.set_page_config(page_title="Resume Strength Analyzer v2", layout="centered")

# 🌸 Custom Pink Theme Styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to right, #ffe6f0, #fff0f5);
    }
    .title {
        text-align: center;
        font-size: 36px;
        font-weight: bold;
        color: #c2185b;
        margin-bottom: 5px;
    }
    .subtitle {
        text-align: center;
        color: #6a1b9a;
        margin-bottom: 30px;
        font-size: 18px;
    }
    .result-box {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0px 8px 20px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    .stButton>button {
        background-color: #ec407a;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        height: 45px;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# 🌸 Header
st.markdown('<div class="title">AI Resume Strength Analyzer - Version 2</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Resume Evaluation with Machine Learning</div>', unsafe_allow_html=True)

# 🌸 Banner Image
st.image("https://images.unsplash.com/photo-1581090700227-4c4f50c0b1b0", use_column_width=True)

# 🌸 Input Area
resume_text = st.text_area("Paste Your Resume Content Below", height=250)

# 🌸 Analyze Button
if st.button("Analyze Resume"):

    tech, soft, overall, feedback = analyze_resume(resume_text)

    st.markdown('<div class="result-box">', unsafe_allow_html=True)

    st.subheader("Analysis Summary")

    st.progress(overall / 100)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Technical Score", f"{tech}/100")

    with col2:
        st.metric("Soft Skills Score", f"{soft}/100")

    with col3:
        st.metric("Overall Score", f"{overall}/100")

    st.write("")
    st.success(feedback)

    st.markdown('</div>', unsafe_allow_html=True)
