from distutils.cmd import Command
from tkinter import *
import tkinter as tk
from tkinter import ttk

kalk=tk.Tk()
kalk.title("kalkulators")
kalk.geometry("400x600")

def btnClick(number):
    current=e.get()
    e.delete(0,END)
    nextNumber=str(current)+str(number)
    e.insert(0,nextNumber)
    return 0
def Clear():
    e.delete(0,END)
    num1=0
    mathOp=""
    return 0

e=Entry(kalk, width=15, bd=20)
e.grid(row=0, column=0, columnspan=4)


btn0=Button(kalk,text="0",padx="40",pady="20", command=lambda:btnClick(0))
btn0.grid(row=5,column=1)

btn1=Button(kalk,text="1",padx="40",pady="20", command=lambda:btnClick(1))
btn1.grid(row=4,column=0)

btn2=Button(kalk,text="2",padx="40",pady="20", command=lambda:btnClick(2))
btn2.grid(row=4,column=1)

btn3=Button(kalk,text="3",padx="40",pady="20", command=lambda:btnClick(3))
btn3.grid(row=4,column=2)



btn4=Button(kalk,text="4",padx="40",pady="20", command=lambda:btnClick(4))
btn4.grid(row=3,column=0)

btn5=Button(kalk,text="5",padx="40",pady="20", command=lambda:btnClick(5))
btn5.grid(row=3,column=1)

btn6=Button(kalk,text="6",padx="40",pady="20", command=lambda:btnClick(6))
btn6.grid(row=3,column=2)

btn7=Button(kalk,text="7",padx="40",pady="20", command=lambda:btnClick(7))
btn7.grid(row=2,column=0)

btn8=Button(kalk,text="8",padx="40",pady="20", command=lambda:btnClick(8))
btn8.grid(row=2,column=1)

btn9=Button(kalk,text="9",padx="40",pady="20", command=lambda:btnClick(9))
btn9.grid(row=2,column=2)

btnC=Button(kalk,text="C",padx="40",pady="20", command=lambda:btnClick(C))
btnC.grid(row=1,column=0)

btnplus=Button(kalk,text="+",padx="40",pady="20", command=lambda:btnClick(+))
btnplus.grid(row=4,column=3)

btnminus=Button(kalk,text="-",padx="40",pady="20", command=lambda:btnClick(-))
btnminus.grid(row=3,column=3)

btntimes=Button(kalk,text="*",padx="40",pady="20", command=lambda:btnClick(*))
btntimes.grid(row=2,column=3)

btndalits=Button(kalk,text="/",padx="40",pady="20", command=lambda:btnClick(/))
btndalits.grid(row=1,column=3)

btnequals=Button(kalk,text="=",padx="40",pady="20", command=lambda:btnClick(=))
btnequals.grid(row=5,column=3)

btncomats=Button(kalk,text="log",padx="40",pady="20", command=lambda:btnClick(,))
btncomats.grid(row=5,column=2)

btnplusminus=Button(kalk,text="+/-",padx="40",pady="20", command=lambda:btnClick(+/-))
btnplusminus.grid(row=5,column=0)

btnx2=Button(kalk,text="x2",padx="40",pady="20", command=lambda:btnClick(x2))
btnx2.grid(row=1,column=0)













kalk.mainloop()