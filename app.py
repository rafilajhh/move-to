import streamlit as st

NEW_URL = "https://boxd-checker.firafi.my.id"

st.title("Website Moved")
st.write("This website has moved.")
st.markdown(f"Go to the new website: [{NEW_URL}]({NEW_URL})")
st.caption("You will be redirected automatically in 5 seconds.")

st.markdown(
	f'<meta http-equiv="refresh" content="5;url={NEW_URL}">',
	unsafe_allow_html=True,
)