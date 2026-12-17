import streamlit as st

st.title("小檗碱溶液配制计算器")

c = st.number_input("浓度 (mg/mL)")
v = st.number_input("体积 (mL)")

if st.button("计算"):
    m = c * v
    st.write("需要称取", m, "mg")