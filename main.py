import sqlalchemy
import streamlit as st
import pandas as pd

engine = sqlalchemy.create_engine("sqlite:///database.db")

st.set_page_config(page_title="Smart List")

st.markdown("# Smart List")

st.markdown("## Import your history")
open_file = st.file_uploader("Choose a CSV file", type=["csv"])

if open_file:
    df = pd.read_csv(open_file)
    df = st.data_editor(df)

    if st.button("Register Data"):
        df.to_sql("shopping_list", engine, if_exists="append", index=False)
        st.success("Data registered successfully!")