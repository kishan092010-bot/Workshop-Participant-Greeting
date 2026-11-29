from tkinter import *
from datetime import date

# Creating Window, Title, & Size
root = Tk()
bg_color = root.configure(bg = "#FFE4E1")
title = root.title("Workshop Participant Greeting")
geometry = root.geometry("700x500")

# Label to dislay text: "Workshop Welcome Desk"
heading = Label(master = root, text = "Workshop Welcome Desk",
                fg = "Black", bg = "#E9D4E9", 
                height = 1, width = 300,
                highlightbackground = "black",
                highlightthickness = 1
               )

# Name Input - Name label & Entry widget for entering user's name
name_label = Label(master = root, text = "Participant Name:", 
                   bg = "#FFE4E1"
                  )
name_entry = Entry(master = root,
                   highlightbackground="black",
                   highlightthickness=1
                  )

# Function
def display_welcome():

    # Read the participant's name from the entry widget
    name = name_entry.get()

    # Clears the previous response
    text_box.delete(1.0, END) 

    # Welcome message:
    greet = "Welcome to this workshop " + name + "!"
    today_date = "\nDate:" + str(date.today())

    # Inserts the messages into Text Widget
    text_box.insert(END, greet)
    text_box.insert(END, today_date)


# Text Box
text_box = Text(bg="#E0FFFF",
                highlightbackground="black",
                highlightthickness=1
               )

# Button
welcome_button = Button(text = "Press here", command = display_welcome)

# Arrange the widgets
heading.pack()
name_label.pack()
name_entry.pack()
welcome_button.pack()
text_box.pack()

# Tkinter event loop to keep the window running
mainloop()
