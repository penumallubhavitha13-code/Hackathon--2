from tkinter import *
root=TK()
root.title ("First gui")
root.geometry("300x200")


Label (root,text="Enter your name").grid(row=0,column=0)
 entry=Entry(root)
 entry.grid(row=0,column=1)
def greet():
    a=entry.get()
    label(root,text="hello,{a}").grid(row=2,column=1)
    Button(root,text="Click me",command=greet).grid(row=1,column=1)
root.mainloop()


        


    

