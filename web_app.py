import streamlit as st

st.set_page_config(
    page_title="AI Compound Investment Assistant",
    page_icon="📈",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}
[data-testid="stSidebar"] {
    background-color: #111C30;
}
h1, h2, h3 {
    color: #06B6D4;
}
</style>
""", unsafe_allow_html=True)

st.title("AI COMPOUND INVESTMENT ASSISTANT")

st.caption(
    "Calculadora financiera | Machine Learning | Asistente IA"
)

st.success("¡La versión web está funcionando!")

st.info(
    "Aquí integraremos la calculadora, el comparador, "
    "el modelo de Machine Learning y el asistente IA."
)