from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("DENOMINATION Calculator")
root.geometry('650x400')
upload = Image.open("app_img.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg ='light blue')
label.place(x=180,y=20)
label1=Label(root,text="hey user!WELCOME TO DENOMINATION CALCULATOR",bg='light blue')
label1.place(relx=0.5,y=340,anchor=CENTER)
def msg():
    messagebox.showinfo("DENOMINATION CALCULATOR","This is a simple calculator that helps you to calculate the total amount of money you have based on the denominations you input. You can enter the number of bills or coins you have for each denomination, and the calculator will give you the total amount. It's a handy tool for managing your finances and keeping track of your cash.")