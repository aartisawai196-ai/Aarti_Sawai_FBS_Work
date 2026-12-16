import tkinter as t
root=t.Tk()
root.title("This is my first GUI")
root.geometry("800x400")
# lb1=t.Label(root,text="First App",bg="blue", fg="pink",font=("Comic Sans MS",18))
# lb1.pack()


# t.Label(root,text="Top",bg="blue",fg="pink",font=("Comic Sans MS",25)).pack(side="top")
# t.Label(root,text="Bottom",bg="blue",fg="pink",font=("Comic Sans MS",25)).pack(side="bottom")
# t.Label(root,text="Left",bg="blue",fg="pink",font=("Comic Sans MS",25)).pack(side="left")
# t.Label(root,text="Right",bg="blue",fg="pink",font=("Comic Sans MS",25)).pack(side="right")


e=t.Entry(root,bg="blue")
l=t.Label(root,text="Enter the name")
l1=t.Label(root,text="",bg="blue",fg="")
l.grid(row=1,column=1)

e.grid(row=2,column=1)
def show():
    data=e.get()
    l.config(text="Your name is"+data)
    print(data)
b=t.Button(root,text="Submit",command=show)
b.grid(row=3,column=1)
root.mainloop()