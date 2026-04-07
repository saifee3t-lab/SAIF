#-----------------------------------------------------------------------------------------------
# سيف الدين عيسى الوخيان ID:202401239
from tkinter import *
from students import read_students



def findStudent(firstName, lastName):
    students = read_students()
    for s in students:
        if s[0].lower() == firstName.lower() and s[1].lower() == lastName.lower():
         return s
    return None
#-------------------------------------------------------------------------------------
def studentExist(firstName,lastName):
    return findStudent(firstName,lastName) is not None
#--------------------------------------------------------------------------------------
def open_search_window():
    search_win = Toplevel()
    search_win.title("Student Search")
    search_win.geometry("300x200")
    search_win.resizable(False, False)   


    Label(search_win, text="First Name", font=('Comic Sans MS', 10)).pack()
    first_entry = Entry(search_win,font=("Comic Sans MS", 10))
    first_entry.pack()

    Label(search_win, text="Last Name", font=("Comic Sans MS", 10)).pack()
    last_entry = Entry(search_win,font=("Comic Sans MS", 10))
    last_entry.pack()

    N = "When you click the search button\nthe result will appear here."
    result_label = Label(search_win, text= N, fg="blue", font=("Arial", 10, "bold"))
    result_label.pack(pady=10)

    

    def search_student():
        first = first_entry.get().strip().lower()
        last = last_entry.get().strip().lower()

        students = read_students()

        for s in students:
            if s[0].lower() == first and s[1].lower() == last:
                result_label.config(
                    text=f"Name: {s[0]} {s[1]}\nGrade: {s[2]}",fg= 'green'
                )
                return
        if not first or not last:
            result_label.config(text="Please enter all requirements",fg ='red')
            return
        result_label.config(text="Student not found",fg ='red')

    
    Button(search_win, text="Search",font=("Comic Sans MS", 10), command=search_student).pack()


    # سيف الدين عيسى الوخيان ID:202401239
#----------------------------------------------------------------------------------------------------------