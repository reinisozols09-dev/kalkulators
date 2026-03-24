from distutils.cmd import Command
from tkinter import *
import tkinter as tk
from tkinter import ttk

kalk=tk.Tk()
kalk.title("kalkulators")
kalk.geometry("400x600")




e = Entry(kalk, width=16, font=('Arial', 24), bd=4, justify='right')
e.grid(row=0, column=0, columnspan=3, padx=10, pady=20)

def btnClick(number):
    current = e.get()
    e.delete(0, END)
    nextNumber = str(current) + str(number)
    e.insert(0, nextNumber)

def btnClear():
    e.delete(0, END)

def btnBack():
    current = e.get()
    e.delete(0, END)
    e.insert(0, current[:-1])

def btnEqual():
    expr = e.get()
    try:
        result = eval(expr)  # for simple calculator usage
        e.delete(0, END)
        e.insert(0, str(result))
    except Exception:
        e.delete(0, END)
        e.insert(0, "Error")


btn7 = Button(kalk, text="7", padx=40, pady=20, command=lambda: btnClick(7))
btn7.grid(row=2, column=0)

btn8 = Button(kalk, text="8", padx=40, pady=20, command=lambda: btnClick(8))
btn8.grid(row=2, column=1)

btn9 = Button(kalk, text="9", padx=40, pady=20, command=lambda: btnClick(9))
btn9.grid(row=2, column=2)

btn4 = Button(kalk, text="4", padx=40, pady=20, command=lambda: btnClick(4))
btn4.grid(row=3, column=0)

btn5 = Button(kalk, text="5", padx=40, pady=20, command=lambda: btnClick(5))
btn5.grid(row=3, column=1)

btn6 = Button(kalk, text="6", padx=40, pady=20, command=lambda: btnClick(6))
btn6.grid(row=3, column=2)

btn1 = Button(kalk, text="1", padx=40, pady=20, command=lambda: btnClick(1))
btn1.grid(row=4, column=0)

btn2 = Button(kalk, text="2", padx=40, pady=20, command=lambda: btnClick(2))
btn2.grid(row=4, column=1)

btn3 = Button(kalk, text="3", padx=40, pady=20, command=lambda: btnClick(3))
btn3.grid(row=4, column=2)

btn0 = Button(kalk, text="0", padx=40, pady=20, command=lambda: btnClick(0))
btn0.grid(row=5, column=1)


btnAdd = Button(kalk, text="+", padx=39, pady=20, command=lambda: btnClick('+'))
btnAdd.grid(row=2, column=3)

btnSub = Button(kalk, text="-", padx=40, pady=20, command=lambda: btnClick('-'))
btnSub.grid(row=3, column=3)

btnMul = Button(kalk, text="", padx=40, pady=20, command=lambda: btnClick(''))
btnMul.grid(row=4, column=3)

btnDiv = Button(kalk, text="/", padx=40, pady=20, command=lambda: btnClick('/'))
btnDiv.grid(row=5, column=3)

btnDot = Button(kalk, text=".", padx=41, pady=20, command=lambda: btnClick('.'))
btnDot.grid(row=5, column=0)

btnEqual = Button(kalk, text="=", padx=40, pady=20, command=btnEqual)
btnEqual.grid(row=5, column=2)


btnC = Button(kalk, text="C", padx=40, pady=20, command=btnClear)
btnC.grid(row=1, column=0)

btnBack = Button(kalk, text="⌫", padx=40, pady=20, command=btnBack)
btnBack.grid(row=1, column=1)

kalk.mainloop()