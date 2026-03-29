from tkinter import *
window = Tk()

window.title("demo window")
window.geometry("400x300")


entry =Entry(fg="black", bg="grey", width=50, font=('Arial', 12))

entry.pack()
button=Button(text="demo",fg = "white",bg = "black")
button.pack()
textbox = Text(fg="black",bg="grey",height=10)
textbox.pack()
window.mainloop()