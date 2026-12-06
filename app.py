import streamlit as st
import pandas as pd
import google.generativeai as genai

st.set_page_config(
    page_title="IA para Análise de Dados",
    page_icon="🤖",
    layout="wide"
)

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🤖 IA para Análise de Dados")

arquivo = st.file_uploader(
    "Envie um arquivo CSV ou Excel",
    type=["csv", "xlsx"]
)

if arquivo:

    if arquivo.name.endswith(".csv"):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_excel(arquivo)

    st.subheader("Prévia dos Dados")
    st.dataframe(df.head())

    pergunta = st.text_area(
        "Faça uma pergunta sobre os dados"
    )

    if st.button("Analisar"):

        prompt = f"""
Você é um analista de dados.

Dados:

{df.head(100).to_string()}

Pergunta:
{pergunta}

Responda em português.
"""

        with st.spinner("Analisando..."):
            resposta = model.generate_content(prompt)

        st.subheader("Resposta da IA")
        st.write(resposta.text)
