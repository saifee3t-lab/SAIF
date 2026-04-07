from tkinter import *
from search import open_search_window
from show_students import open_show_students
from search import *
from students import  *
print(read_students())
print("")
print(findStudent('lina','yousef'))
print(studentExist('Ali','Ahmad'))

root = Tk()
root.title("Students Management")

Button(root, text="Search Student", command=open_search_window,font=("Arial", 10, "bold")).pack()
Button(root, text="Show Students List", command=open_show_students,font=("Arial", 10, "bold")).pack()

root.mainloop()