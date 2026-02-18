import streamlit as st
from model import analyze_resume

st.set_page_config(page_title="Resume Strength Analyzer", layout="centered")

# Custom Styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .title {
        text-align: center;
        font-size: 32px;
        font-weight: 600;
        margin-bottom: 10px;
    }
    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 30px;
    }
    .result-box {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.05);
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">AI Resume Strength Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Evaluate your resume using Machine Learning</div>', unsafe_allow_html=True)

resume_text = st.text_area("Paste Your Resume Content Below", height=250)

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
    st.info(feedback)

    st.markdown('</div>', unsafe_allow_html=True)
