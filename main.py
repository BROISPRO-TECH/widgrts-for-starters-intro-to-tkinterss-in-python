from tkinter import *
window = Tk()

window.title("demo window")
window.geometry("400x300")

label =Label(text = "This is my first class of tkinters",fg = "white",bg = "green",height = 2,width = 50,font = ("Arial",12))
label.pack()
label_2 =Label(text = "This is my first coding class of python using tkinter before it i have done game development with pygame ,oops and the basics of python and before it i did html,css,\njs in this module we will learn about widgets and how to write paragraphs in python and the execution is very similar to html \nbut the code is very different .",fg = "black",bg = "cyan",height = 20,width = 130,font = ("Arial",12)) 
label_2.pack()
entry =Entry(fg="black", bg="grey", width=50,height=2, font=('Arial', 12))

entry.pack()
window.mainloop()