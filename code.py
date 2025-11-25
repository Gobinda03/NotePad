from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename, asksaveasfilename
import os


# New File
def newFile():
    global file
    root.title("Untitled - NotePad")
    file=None
    TextArea.delete(1.0, END)

# Open File
def openFile():
    global file
    file = askopenfilename(defaultextension=".txt", filetypes=[("ALL Files","*.*"),("Text Documents", "*.txt")])
    if file == "":
        file = None
    else:
        root.title(os.path.basename(file) + " - NotePad")
        TextArea.delete(1.0, END)
        f = open(file, "r")
        TextArea.insert(1.0, f.read())
        f.close()

# Save File
def saveFile():
    global file
    if file == None:
        file = asksaveasfilename(initialfile='Untitled.txt', defaultextension=".txt", filetypes=[("ALL Files","*.*"),("Text Documents", "*.txt")])
        if file == "":
            file = None
        else:
            f = open(file, "w")
            f.write(TextArea.get(1.0, END))
            f.close()

            root.title(os.path.basename(file)+ " - NotePad")
    else:
        f = open(file, "w")
        f.write(TextArea.get(1.0, END))
        f.close()

# Quit
def exitApp():
    root.destroy()

# Cut
def cut():
    TextArea.event_generate(("<<Cut>>"))

# Copy 
def copy():
    TextArea.event_generate(("<<Copy>>"))

# Paste
def paste():
    TextArea.event_generate(("<<Paste>>"))

# About
def about():
    showinfo("NotePad", "NotePad-2025")

# =================================================#

if __name__ == "__main__":

    #tkinter setup
    root = Tk()
    root.title("Untitled - Notepad")
    # root.wm_iconbitmap("icon.png")
    root.geometry("644x788")

    # textarea
    TextArea = Text(root, font="lucida 13")
    file = None
    TextArea.pack(expand=True, fill=BOTH)

    # Menubar
    Menubar = Menu(root)
    FileMenu = Menu(Menubar, tearoff=0)

    # New File
    FileMenu.add_command(label="New", command=newFile)

    # Opening existing file
    FileMenu.add_command(label="Open", command=openFile)

    # Save
    FileMenu.add_command(label="Save", command=saveFile)
    FileMenu.add_separator()

    # Exit
    FileMenu.add_command(label="Exit", command=exitApp)

    Menubar.add_cascade(label="File", menu=FileMenu)

    # -------------------------------------------------------

    EditMenu = Menu(Menubar, tearoff = 0)
    # cut, copy & paste
    EditMenu.add_command(label="Cut", command=cut)
    EditMenu.add_command(label="Copy", command=copy)
    EditMenu.add_command(label="Paste", command=paste)

    Menubar.add_cascade(label="Edit", menu=EditMenu)

    # --------------------------------------------------------

    HelpMenu = Menu(Menubar, tearoff=0)
    HelpMenu.add_command(label="About NotePad", command=about)
    Menubar.add_cascade(label="Help", menu= HelpMenu)

    # ---------------------------------------------------------

    root.config(menu=Menubar)

    Scroll = Scrollbar(TextArea)
    Scroll.pack(side=RIGHT, fill=Y)
    Scroll.config(command=TextArea.yview)
    TextArea.config(yscrollcommand=Scroll.set)


    # ---------------------------------------------------------

    root.mainloop()

# _______________________________________________________________
# ***************************************************************
