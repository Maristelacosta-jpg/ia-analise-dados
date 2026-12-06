import streamlit as st
import pandas as pd
import google.generativeai as genai

st.set_page_config(
    page_title="IA para Análise de Dados",
    page_icon="🤖",
    layout="wide"
)

try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    model = genai.GenerativeModel("gemini-1.5-flash")
except Exception as e:
    st.error(f"Erro ao configurar Gemini: {e}")
    st.stop()

st.title("🤖 IA para Análise de Dados")

arquivo = st.file_uploader(
    "Envie um arquivo CSV ou Excel",
    type=["csv", "xlsx"]
)

if arquivo:

    try:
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

            if not pergunta.strip():
                st.warning("Digite uma pergunta.")
                st.stop()

            prompt = f"""
Você é um analista de dados especialista.

Dados da planilha:

{df.head(50).to_string()}

Pergunta:
{pergunta}

Responda em português de forma clara e objetiva.
"""

            with st.spinner("Analisando..."):

                try:
                    resposta = model.generate_content(prompt)

                    if hasattr(resposta, "text"):
                        st.subheader("Resposta da IA")
                        st.write(resposta.text)
                    else:
                        st.error("A IA não retornou resposta.")

                except Exception as erro:
                    st.error(f"Erro ao consultar Gemini: {erro}")

    except Exception as erro:
        st.error(f"Erro ao ler arquivo: {erro}")

import streamlit as st

st.set_page_config(
    page_title="Copiloto Financeiro",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Copiloto Financeiro")

st.markdown("""
Bem-vinda ao seu dashboard financeiro!

Faça upload de uma planilha para analisar:
- Receitas
- Despesas
- Lucro
- Fluxo de Caixa
""")

arquivo = st.file_uploader(
    "Selecione uma planilha",
    type=["xlsx", "csv"]
)

if arquivo:
    st.success(f"Arquivo carregado: {arquivo.name}")
