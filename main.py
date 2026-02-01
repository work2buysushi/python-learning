from tkinter import Menu

import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont

root = ctk.CTk()
root.geometry("1280x720")

class NewFrame(ctk.CTkFrame):
    def __init__(self, master, width, height, relx, rely, **kwargs):
        super().__init__(master)
        try:
            self.configure(fg_color=kwargs['fg'])
        except:
            pass

        self.place(relx=relx, rely=rely, relwidth=width, relheight=height)

class NewLabel(ctk.CTkLabel):
    def __init__(self, master, x, y, w, h, text, **kwargs):
        super().__init__(master)
        try:
            self.configure(fg_color=kwargs['fg'], text=text)
        except:
            self.configure(text=text)
        self.place(relx=x, rely=y, relwidth=w, relheight=h)

        try:
            self.configure(font=kwargs['font'])
        except:
            pass

class NewImage(ctk.CTkImage):
    def __init__(self, path, w, h):
        width = root.winfo_width()*w
        height = root.winfo_height()*h
        super().__init__(dark_image=Image.open(path),size=(width,height))

class NewButton(ctk.CTkButton):
    def __init__(self, master, x, y, w, h, text, todo, **kwargs):
        try:
            super().__init__(master, image=kwargs['img'])
        except:
            super().__init__(master)

        try:
            self.configure(fg_color=kwargs['fg'],hover_color=kwargs['hover_color'], text=text, command=todo)
        except:
            self.configure(text=text, command=todo)
        self.place(relx=x, rely=y, relwidth=w, relheight=h)


content_frame = NewFrame(root, 0.82, 1, 0.19, 0, fg='#403F4C')
def content_clear():
    for child in content_frame.winfo_children():
        child.destroy()

def main_content():
    content_clear()
    main_name = NewLabel(content_frame, 0, 0, 1, 0.15, 'Main Dishes!', font=('Arial', 24), fg='#2C2B3C')


food_icon = NewImage('icon.png', 0.15, 0.15)
menubar = NewFrame(root, 0.2, 1, 0, 0, fg='#A55550')
title = NewLabel(menubar, 0, 0, 1,0.1, 'Favourite Food' ,fg='#B66D68')
main_dishes = NewButton(menubar, 0, 0.15, 1, 0.12, text='Main', img=food_icon, fg='#B66D68', hover_color='#AF5F5A', todo=main_content )



root.mainloop()