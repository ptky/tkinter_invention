from tkinter import *
# ez nagyon tuff

ablak = Tk()
ablak.title("i'm an inventor")
ablak.geometry("300x30")
szoveg = Label(text="3+3", fg="red", font=("montseerat",16))
szoveg.place(x=0,y=0)
def click():
    eredmeny = Label(text="6", fg="red", font=("montseerat", 16))
    eredmeny.place(x=55,y=0)
    szoveg2 = Label(text="=", fg="red", font=("montseerat",16))
    szoveg2.place(x=40,y=0)
gomb = Button(ablak,text="=",fg="red", command=click)
gomb.place(x=50,y=0)

ablak.mainloop()