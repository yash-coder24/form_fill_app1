import streamlit as st

name = st.text_input("Enter your name")
fname = st.text_input("Enter your father's name")
adr= st.text_area("Enter your address")
st.write("Your name is ", name)
classdata = st.selectbox("Select your class", ["10th", "12th", "Graduation"])
st.write("Your class is ", classdata)

button = st.button("Submit")
if button:
    st.write("Your name is ", name)
    st.write("Your father's name is ", fname)
    st.write("Your address is ", adr)
    st.write("Your class is ", classdata)