from tkinter import *

ventana = Tk()
ventana.geometry("550x450")
ventana.title("INGRESAR USUARIO")
ventana.iconbitmap("D:\APP\logo.ico")

ventana.config(bg="blue")

contenedor = Frame()
contenedor.pack(fill="both",expand="True")
contenedor.config(bg="#2B5697",width="150",height=250)

fondo = PhotoImage(file = "D:/APP/royer2.png")

lbl_fondo = Label(contenedor,image=fondo).place(x=65,y=100)
llb_titulo = Label(contenedor,text="BIENVENIDO",bg="white",fg="#2244da",font=("Arial",20))
llb_titulo.pack()

contenedor.mainloop()

