from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("DENOMINATION Calculator")
root.geometry('650x400')
upload = Image.open("app_img.jpg")
upload = upload.resize((650, 400), Image.ANTIALIAS)