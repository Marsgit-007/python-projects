from tkinter import *
window=Tk()

def kg_converter():
    tounces.delete("1.0", END)
    tounds.delete("1.0", END)
    tgrams.delete("1.0", END)
    
    
    miles1=float(e1_value.get())*35.274
    tounces.insert(END,miles1)
    

    miles2=float(e1_value.get())*2.20462
    tounds.insert(END,miles2)


    miles3=float(e1_value.get())*1000
    tgrams.insert(END,miles3)
    
b1= Button(window, text= "convert", command=kg_converter)
b1.grid(row=0, column=3)

unit1= "Kg"
unit = Text(window, height=1, width=20)
unit.insert(END,       unit1)
unit.grid(row=0, column=1)

e1_value=StringVar()
e1=Entry(window, textvariable=e1_value)
e1.grid(row=0, column=2)

tgrams = Text(window, height=1, width=20)
tgrams.grid(row=1, column=1)

tounds = Text(window, height=1, width=20)
tounds.grid(row=1, column=2)

tounces = Text(window, height=1, width=20)
tounces.grid(row=1, column=3)

window.mainloop()