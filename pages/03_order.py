import pandas as pd
import streamlit as st

st.set_page_config(layout="wide")

st.title("Order Management Page")
col1, col2= st.columns(2)
 
with col1:
        cus_id=st.text_input("Enter the Customer ID Number")
        date=st.date_input("Enter Order Date")
        status=st.text_input("Enter Order Status")
        if st.button("Submit"):
            order=pd.DataFrame({
                "Customer ID": [cus_id],
                "Order Date": [date],
                "Order Status": [status]
            })
            order.to_csv("order.csv", index=False)
            st.success("Added successfully")

 
with col2:
    try:
        data=pd.read_csv("order.csv")
        st.dataframe(data)
    except FileNotFoundError:
         st.write("No data yet")