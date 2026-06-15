import sqlalchemy
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lista Inteligente", page_icon="🛒")
st.markdown("# Lista Inteligente")

engine = sqlalchemy.create_engine("sqlite:///database.db")

with open("query_inteligente.sql", "r") as query_file:
    query = query_file.read()

try:
    numero_dias_adiante = st.number_input("Dias sem voltar ao mercado adiante",
                                           min_value=1,
                                           max_value=60,
                                           step=1)

    df_stats = pd.read_sql(query, engine)
    df_stats["comprar"] = df_stats["dias_ultima_compra"] + numero_dias_adiante > df_stats["avg_diff_dias"]
    df_compra = df_stats[df_stats["comprar"]]
except Exception as err:
    print(err)
    df_compra = pd.DataFrame()

if df_stats.empty:
    st.warning("Não há dados históricos suficientes. Registre mais compras.")
else:
    st.dataframe(df_compra)

st.markdown("## Importar Histórico")
open_file = st.file_uploader("Escolha um arquivo CSV", type=["csv"])

if open_file:
    df = pd.read_csv(open_file)
    df = st.data_editor(df)

    if st.button("Registrar Dados"):
        df.to_sql("compras", engine, if_exists="append", index=False)
        st.success("Dados registrados com sucesso!")