# from tkinter import *

# # Window configuration

# window = Tk() # Instantiate an instance of a tkinter window

# window.geometry("500x500") # Set the window size
# window.title("Barbu") # Set the window title

# icon = PhotoImage(file='BarbuIcon.png') # Create a photo image object
# photo = PhotoImage(file='Barbu.png') 

# window.iconphoto(True, icon) # Set the window icon

# window.configure(bg="#000000") # Set the background color

# ### Labels ###

# # label = Label(window,
# #             #   text="Barbu!",
# #             #   font=('Arial',40,'bold'),
# #               fg="#902AB5",
# #               bg='black',
# #               bd=10,
# #               padx=20,
# #               pady=20,
# #               image=photo,
# #               compound='bottom')

# # label.place(x = 200, y = 20)

# ### Buttons ###

# # def click():
# #     print("Button Clicked!")

# # button = Button (window, text="Click Me!")

# # button.config(command = click)
# # button.config(bg="#902AB5", fg="white", font=('Arial', 12, 'bold'))
# # button.config(activebackground="#F95EFE", activeforeground="white")
# # button.config(image = photo, compound = 'top')

# # button.place(x = 0, y = 0)

# # button.config(state = "active") # Activate the button, can also be set to "disabled"

# ### Entry Widgets ###

# # entry = Entry()

# # entry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5) # , bd = 5, show = '*' show replaces all the characters with some its input, bd sets a border
# # entry.config(state = "active") # Activate the entry, can also be set to "disabled"

# # def submit():
# #     username = entry.get()
# #     print(username)
# #     entry.config(state = "disabled")

# # submitButton = Button(window, text = "Submit", command = submit)

# # entry.place(x = 0, y = 0)

# ### Frames ###

# # frame = a rectangular container to group and hold widgets

# # frame = Frame(window,bg="pink",bd=5,relief=SUNKEN)
# # frame.pack()

# # Button(frame,text="W",font=("Consolas",25),width=3).pack(side=TOP)
# # Button(frame,text="A",font=("Consolas",25),width=3).pack(side=LEFT)
# # Button(frame,text="S",font=("Consolas",25),width=3).pack(side=LEFT)
# # Button(frame,text="D",font=("Consolas",25),width=3).pack(side=LEFT)




# window.mainloop() # Display the window


listA = [1, 2, 3, 4]

total = sum(listA)

print(total)