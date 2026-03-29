import streamlit as st
import Project1_LibrarySystem as pls
import time

st.set_page_config(
    layout="wide"
)

col1, col2 = st.columns([1,2])

with col1:
    st.subheader("Add Student")
    with st.form("Add Student"):
        name = st.text_input("Enter the name of the student")
        stid = st.text_input("Enter the id of the student")
        submit = st.form_submit_button("Submit")

        if submit:
            pls.student(name, stid)
            st.success("Student has been added")
            time.sleep(1.6)
            st.rerun()

    st.subheader("Borrow Book")
    with st.form("Borrow Book"):
        stid = st.text_input("Enter the id of the student")
        book_code = st.text_input("Enter the book code")
        submit = st.form_submit_button("Submit")

        if submit:
            pls.student.borrow_book(stid, book_code)
            st.success("Book issued to the student successfully")
            time.sleep(1.6)
            st.rerun()

with col2:
    st.subheader("Student Data:")
    pls.student.show_all_student()