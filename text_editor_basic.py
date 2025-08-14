import os
from tkinter import *
from tkinter import filedialog,colorchooser,font
from tkinter.messagebox import *
from tkinter.filedialog import *

def change_color():
    color=colorchooser.askcolor(title="pick a color")
    text_area.config(fg=color[1])#index of one because the askcolor() returns the rgb values in one index and the hexadecimal values in the other index

def change_font(*args):
    text_area.config(font=(font_name.get(),font_size.get()))
    pass

def new_file():
    window.title("Untitled")
    text_area.delete(1.0,END)

def open_file():
    file=askopenfilename(defaultextension=".txt",file=[("All Files","*.*"),("Text Documents","*.txt")])

    try:
        window.title(os.path.tracename(file))#sets the window title to whatever the name of the selected file is

        text_area.delete(1.0,END)#delete what is currently in there from the start to the end
        file=open(file,"r")#open the file and put it in reading mode
        text_area.insert(1.0,file.read())#begening at index o, insert everything in the file
    except FileNotFoundError:
        showwarning("File not found")
    except Exception:
        showerror("Could not read the file")
    finally:
        file.close()

def save_file():
    file=filedialog.asksaveasfilename(initialfile="untitled.txt",defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Files","*.txt")])

    if file is None:
        return
    else:
        try:
            window.title(os.path.tracename(file))#set the title of the window to the title the user picks in the above file dialog
            file=open(file,"w")#open the file and put in write mode
            file.write(text_area(1.0,END))

        except Exception:
            showerror("Could not save file")

        finally:
            file.close()

def cut():
    text_area.event_generate("<<Cut>>")

def copy():
    text_area.event_generate("<<Copy>>")

def paste():
    text_area.event_generate("<<Paste>>")

def about():
    showinfo("About this program","This is a program written for you")

def quit():
    window.destroy()

window=Tk()
window.title("text exitor program")

file=None

window_width=500
window_height=500

screen_width=window.winfo_screenwidth()#the width of the monitor the user is on
screen_height=window.winfo_screenheight()

x=int((screen_width/2)-(window_width/2))
y=int((screen_height/2)-(window_height/2))

window.geometry("{}x{}+{}+{}".format(window_width,window_height,x,y))#places the window in the center of the monitor

font_name=StringVar(window)
font_name.set("Arial")

font_size=StringVar(window)
font_size.set("25")

text_area=Text(window,font=(font_name.get(), font_size.get()))#allows us to dynamically set the ont properties

scroll_bar=Scrollbar(text_area)
scroll_bar.pack(side=RIGHT,fill=Y)
text_area.config(yscrollcommand=scroll_bar.set)

window.grid_rowconfigure(0,weight=1)#the weight paramter allows it to expand
window.grid_columnconfigure(0,weight=1)

text_area.grid(sticky=N+E+S+W)#makes the text_area stick to all four sides for purposes of expansion

frame=Frame(window,)
frame.grid()

color_button=Button(frame,text="color",command=change_color)
color_button.grid(row=0,column=0)

font_box=OptionMenu(frame,
                    font_name,#changes the font_name argument before passing, must be a StringVar
                    *font.families(),#the * allows for the list to be expandable and is known as the unpacking operator, while the font.families() returns every single font avaliable to us for us to choose from
                    command=change_font)
font_box.grid(row=0,column=1)

size_box=Spinbox(frame,from_=1,to=100,textvariable=font_size,command=change_font,width=3)#passes the font_size argument into the change_font function, changes the font_size argument before passing
size_box.grid(row=0,column=2)

menu_bar=Menu(window)
window.config(menu=menu_bar)

file_menu=Menu(menu_bar,tearoff=0)#removing tearoff because I don't like it
menu_bar.add_cascade(label="File",menu=file_menu,)
file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
#file_menu.add_separator()#adds a seperator, I don't like it
file_menu.add_command(label="Exit",command=quit)

edit_menu=Menu(menu_bar,tearoff=0)#creating a new edit menu, adding it to the master menu_bar, and removing the tearoff
menu_bar.add_cascade(label="Edit",menu=edit_menu,)
edit_menu.add_command(label="Cut",command=cut)
edit_menu.add_command(label="Copy",command=copy)
edit_menu.add_command(label="Paste",command=paste)

help_menu=Menu(menu_bar,tearoff=0)
menu_bar.add_cascade(label="Help",menu=help_menu,)#in macos, when you have a menu called help, it automatically adds a search bar to the top, that is if the lavel is called help
help_menu.add_command(label="About",command=about)
help_menu.add_command(label="Quit",command=quit)

window.mainloop()