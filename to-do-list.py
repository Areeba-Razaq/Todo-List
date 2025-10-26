from tkinter import *
from tkinter.font import Font
from tkinter import filedialog
import pickle
root = Tk()
root.title("A To-Do List")
root.geometry('500x500')

# specify font
my_font = Font(family="Brush Script MT",size=30,weight="bold")

# create frame
my_frame = Frame(root)
my_frame.pack()

# creating a listbox
my_list = Listbox(my_frame,font=my_font,bg="SystemButtonFace",fg="brown",bd=0,height=5,width=25,
                  highlightthickness=0,selectbackground="brown",activestyle="none")
my_list.pack(side=LEFT,fill=BOTH)

list_items = ['Wash the Clothes','Turn on TV','Eat your Food','Go on morning walk']
for item in list_items:
    my_list.insert(END,item)

# Creating scrollbar
my_scrollbar = Scrollbar(my_frame)
my_scrollbar.pack(side=RIGHT,fill=BOTH)

# Adding scrollbar in list
my_list.config(yscrollcommand=my_scrollbar.set)
my_scrollbar.config(command=my_list.yview)

my_entry = Entry(root,font=("Helvetica",24))
my_entry.pack(pady=20)

# Button_frame = Frame(root)
# Button_frame.pack(pady=20)

def delete():
    my_list.delete(ANCHOR)

def add():
    my_list.insert(END,my_entry.get())
    my_entry.delete(0,END)

def cross_off():
    my_list.itemconfig(my_list.curselection(),fg="black")
    my_list.selection_clear(0,END)

def uncross():
    my_list.itemconfig(my_list.curselection(), fg="brown")
    my_list.selection_clear(0, END)

def delete_crossed():
    count = 0
    while count < my_list.size():
        if my_list.itemcget(count,"fg") == "black":
            my_list.delete(my_list.index(count))
        else:
            count = count+1

def save_list():
    file_name = filedialog.asksaveasfilename(initialdir='C:\\Users\\SMART ICONS\\PycharmProjects\\pythonProject',
                                             title="Saved file",
                                            filetypes=(('DAT files','*.dat'),("ALL files","*.*")))
    if file_name.endswith(".dat"):
        pass
    else:
        file_name = f'{file_name}.dat'

    # delete crossed off items before saving
    count = 0
    while count < my_list.size():
        if my_list.itemcget(count, "fg") == "black":
            my_list.delete(my_list.index(count))
        else:
            count = count + 1

#     grab all stuff from the list
    stuff = my_list.get(0,END)

#     open the file
    output_file = open(file_name,'wb')
    # add stuff to file
    pickle.dump(stuff,output_file)



def delete_list():
    my_list.delete(0,END)

def open_list():
    file_name = filedialog.askopenfilename(initialdir='C:\\Users\\SMART ICONS\\PycharmProjects\\pythonProject',
                                             title="Open file",
                                             filetypes=(('DAT files', '*.dat'), ("ALL files", "*.*"))
                                           )
    if file_name:
       #  delete currently open file
       my_list.delete(0,END)

    # opening the file
    input_file = open(file_name,'rb')

    # loading the data from input file
    stuff = pickle.load(input_file)

    # Showing items of list on screen
    for i in stuff:
        my_list.insert(END,i)





# creating a new menu
my_menu = Menu(root)
root.config(menu=my_menu)

# adding things to menu
file_menu = Menu(my_menu,tearoff=False)
my_menu.add_cascade(label="File",menu=file_menu)

# Add drpdown items
file_menu.add_command(label="Save list",command=save_list)
file_menu.add_command(label="delete list",command=delete_list)
file_menu.add_command(label="Open list",command=open_list)
file_menu.add_separator()



# forming some buttons
delete_button = Button(root,text="Delete item",command=delete,anchor="center",width=12,bg="sky blue")
add_button = Button(root,text="Add item",command=add,anchor="center",width=12,bg="sky blue")
cross_off_button = Button(root,text="Cross off item",command=cross_off,anchor='center',width=12,bg="sky blue")
uncross_button = Button(root,text="Uncross item",command=uncross,anchor='center',width=12,bg="sky blue")
delete_crossed_button = Button(root,text="Delete crossed",command=delete_crossed,anchor='center',width=12,bg="sky blue")

# show buttons on screen
delete_button.place(relx=0.25,rely=0.7)
add_button.place(relx=0.5,rely=0.7)
cross_off_button.place(relx=0.25,rely=0.8)
uncross_button.place(relx=0.5,rely=0.8)
delete_crossed_button.place(relx=0.35,rely=0.9)
root.mainloop()