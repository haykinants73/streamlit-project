import streamlit as st 
import pandas as pd

def read_file(path):
    if "df" in st.session_state:
        return st.session_state["df"]
    else:
        df = pd.read_csv(path)
        st.session_state["df"] = df
        return df

df = read_file("data.csv")

avg_price = df.price.mean()
total_quantity = df.quantity.sum()
revenue = (df.price * df.quantity).sum()
container = st.container()

st.info("Файл успешно обработан")

with container:
    st.metric(
        "Средняя цена", 
        f"{avg_price:,.2f}",
        delta="-12%"
    )

    st.metric(
        "Общее колличество", 
        total_quantity,
        delta="+12"
    )

    st.metric(
        "Общая прибыль", 
        f"${revenue:,.2f}",
        delta="+120"
    )


agg_df = df.groupby("category").price.mean().reset_index()

edited_data = st.data_editor(
    df,
    num_rows="dynamic",
    disabled=["id"]
)

st.download_button(
    "Скачать CSV",
    edited_data.to_csv(index=False),
    file_name="report.csv"
)







