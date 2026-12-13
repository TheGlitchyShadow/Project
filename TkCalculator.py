from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title('Denomination Counter')
root.configure(bg='light grey')
root.geometry('650x450')

upload = Image.open("app.img.jpg")

upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg='light grey')
label.place(x=180, y=20)

label1 = Label(root,
        text="Hey User! Welcome to Denomination Counter Application.",
        bg='light grey')
label1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
        "Alert", "Do you want to calculate the denomination count ?")
    if MsgBox == 'Ok':
        topwin()

button1 = Button(root,
                 text="Let's Get Started !",
                 command = msg,
                 bg = 'white',
                 fg = 'black')
button1.place(x=260, y =360)

def topwin():
    top = Toplevel()
    top.title("Denomination Calculation")
    top.configuration(bg='light grey')
    top.geometry('600x350+50+50')

    label = Label(top,
                  text="Enter total amount",
                  bg='light grey')
    entry = Entry(top)
    lbl = Label(top,
                text = "Here are number of notes for each denomination",
                bg = 'light grey')