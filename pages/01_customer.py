import pandas as pd
import streamlit as st

st.set_page_config(layout="wide")

st.title("Customer Management Page")
col1, col2= st.columns(2)
 
with col1:
        full_name=st.text_input("Enter Your Full Name")
        phone_number=st.text_input("Enter your Phone Number")
        address=st.text_area("Enter your Address")
        if st.button("Submit"):
            customer=pd.DataFrame({
                "Full Name": [full_name],
                "Phone": [phone_number],
                "Address": [address]
            })
            customer.to_csv("Customer.csv", index=False)
            st.success("Added successfully")
 
with col2:
    try:
        data=pd.read_csv("Customer.csv")
        st.dataframe(data)
    except FileNotFoundError:
         st.write("No data yet")