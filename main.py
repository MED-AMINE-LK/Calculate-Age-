######
from tkinter import *
from tkinter import messagebox


#The Main Window
root = Tk()

#The Title
root.title("Calculate Age")

#Dimensions
root.geometry("400x300")


#Age Label
App_text = Label(root, text="Write Your Age", height=3, font=("Times New Roman",20,"bold" ),fg="red")
App_text.pack()


#Input For Age 
age = StringVar()

age.set("00")

age_input = Entry(root, width= 2, font= ("Times New Roman",30), textvariable=age)
age_input.pack()


#calculate Function
def calculate():
    the_age_value = age.get()
    
    months = int( the_age_value) * 12
    weeks = months *4
    days = int(the_age_value) * 365
    
    line_one = f"Your Age In Months Is : {months}"
    line_two = f"Your Age In Weeks Is : {weeks}"
    line_three = f"Your Age In Days Is : {days}"

    all_lines = [line_three, line_two, line_three]

    messagebox.showinfo("Your Age In All Units Time","\n".join(all_lines))




#Calculate Button
btn = Button(root, text= "Calculate", width= 20 , height=2, bg="#e91e63", fg="white", borderwidth=0, command=calculate )
btn.pack(pady=(20, 0))


# Infinite Run App
root.mainloop()
