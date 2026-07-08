import pandas as pd
import streamlit as st

st.set_page_config(layout="wide")

st.title("Item Management Page")
col1, col2= st.columns(2)
 
with col1:
        item_name=st.text_input("Enter Item Name")
        price=st.number_input("Enter Item Price")
        if st.button("Submit"):
            item=pd.DataFrame({
                "Item Name": [item_name],
                "Price": [price]
            })
            item.to_csv("item.csv", index=False)
            st.success("Added successfully")

 
with col2:
    try:
        data=pd.read_csv("item.csv")
        st.dataframe(data)
    except FileNotFoundError:
         st.write("No data yet")