#-----------------------------------------------------------------------------------------------
# سيف الدين عيسى الوخيان ID:202401239
from tkinter import *
from tkinter import ttk
from students import *

def open_show_students():
    show = Toplevel()
    show.title("show students")
    show.geometry("800x700")

    columns = ("First Name", "Last Name", "Grade")

    style = ttk.Style()
    style.theme_use("default")

    style.configure("Treeview",
                    font=("Arial", 10, "bold"),
                    rowheight=25)

    style.configure("Treeview.Heading",foreground="#333333",
                    font=("Arial", 12, "bold"))

    tree = ttk.Treeview(show, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    tree.pack(fill="both", expand=True, padx=10, pady=10)


    students = read_students()


    for student in students:
        tree.insert("", END, values=student)
# سيف الدين عيسى الوخيان ID:202401239
#-----------------------------------------------------------------------------------------------
