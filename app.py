import streamlit as st

st.set_page_config(
    page_title="IA para Análise de Dados",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 IA para Análise de Dados")

arquivo = st.file_uploader(
    "Envie um CSV ou Excel",
    type=["csv", "xlsx"]
)

if arquivo:
    st.success(f"Arquivo carregado: {arquivo.name}")
