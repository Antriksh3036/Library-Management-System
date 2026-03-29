import streamlit as st
import Project1_LibrarySystem as pls
import time

st.set_page_config(
    layout="wide"
)

col1, col2 = st.columns([1,2])

with  col1:
    st.subheader("Add Books")
    with st.form("add_book_form"):
        name = st.text_input("Enter book name")
        code = st.text_input("Enter book code")
        copies = st.number_input("Enter copies", min_value=1, step=1)
        submit = st.form_submit_button("Submit")

        if submit:
            pls.book(name, code, copies)
            st.success("Book added successfully")
            time.sleep(1.7)
            st.rerun()

    st.subheader("Remove Books")
    with st.form("Remove a Book"):
        code = st.text_input("Enter the code of the book")
        submit=st.form_submit_button("Submit")

        if submit:
            pls.book.remove_book(code)
            st.success("Book has been removed successfully")
            time.sleep(1.7)
            st.rerun()

with col2:
    st.subheader("Available Books:")
    pls.book.show_books()

