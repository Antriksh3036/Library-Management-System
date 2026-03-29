import shelve 
import streamlit as st


class book:
    def __init__(self, name, code, copies):
        self.name = name
        self.code = code
        self.copies = copies

        s = shelve.open("Code")
        s[self.code] = self.name
        s.close()

        s = shelve.open("Copies")
        s[self.code] = self.copies
        s.close()

    @staticmethod
    def show_books():
        s1 = shelve.open("Code")
        s2 = shelve.open("Copies")
        dict = {
            "Name":[],
            "Code":[],
            "Copies":[]
        }
        for key in s1:
            dict["Name"].append(s1[key])
            dict["Code"].append(key)
            dict["Copies"].append(s2[key])
        st.dataframe(dict)
        s1.close()
        s2.close()

    @staticmethod
    def available(code):
        s = shelve.open("Copies")
        if code in s:
            if s[code] > 0:
                s.close()
                return 1
            elif s[code] == 0:
                s.close()
                return 0
        else:
            s.close()
            return -1

    @staticmethod
    def remove_book(code):
        s1 = shelve.open("Code")
        s2 = shelve.open("Copies")
        if code in s1:
            del s1[code]
        if code in s2:
            del s2[code]
        s1.close()
        s2.close()


class student:
    def __init__(self, student_name, student_id):
        self.student_name = student_name
        self.student_id = student_id
        self.books_borrowed = 0

        s = shelve.open("Student_id")
        s[self.student_id] = student_name
        s.close()

        s = shelve.open("Student_Data")
        s[self.student_id] = self.books_borrowed
        s.close()

    @staticmethod
    def show_all_student():
        s1 = shelve.open("Student_id")
        s2 = shelve.open("Student_Data")
        dict = {
            "student_id":[],
            "student_name":[],
            "borrowed_books":[]
        }
        for key in s1:
            dict["student_id"].append(key)
            dict["student_name"].append(s1[key])
            dict["borrowed_books"].append(s2[key])

        st.dataframe(dict)
        s1.close()
        s2.close()

    @staticmethod
    def borrow_book(student_id, book_code):
        avail = book.available(book_code)
        if avail == 1:
            s1 = shelve.open("Student_Data")
            s2 = shelve.open("Copies")
            s1[student_id] += 1
            s2[book_code] -= 1
            s1.close()
            s2.close()
        elif avail == 0:
            st.error("Book is out of stock for now")
        else:
            st.error("Wrong Book_code")
