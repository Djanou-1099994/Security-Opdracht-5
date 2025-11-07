from tkinter import *

root = Tk()

root.title("Cryptography")
root.geometry("600x360")

placeholder_decrypted_version = 'Decrypted word'
placeholder_encrypted_version = 'Encrypted word'
placeholder_enter_key = 'Key'
switched = False

root.bind("<1>", lambda e: e.widget.focus_set())

def caesar_cipher():
    encrypted_version.delete(0, 'end')
    decrypted_version.delete(0, 'end')
    enter_key.delete(0, 'end')
    add_encrypted_version()
    add_decrypted_version()
    add_enter_key()
    decrypted_version.place(x=80, y=180)
    encrypted_version.place(x=300, y=180)
    switch_button.place(x=250, y=180)
    enter_key.place(x=80, y=150)

def erase_enter_key(event=None):
    if enter_key.get() == placeholder_enter_key:
        enter_key.delete(0, 'end')
        enter_key.config(fg="black")


def add_enter_key(event=None):
    if enter_key.get() == '':
        enter_key.insert(0, placeholder_enter_key)
        enter_key.config(fg="gray")


def erase_decrypted_version(event=None):
    if decrypted_version.get() == placeholder_decrypted_version:
        decrypted_version.delete(0, 'end')
        decrypted_version.config(fg="black")


def add_decrypted_version(event=None):
    if decrypted_version.get() == '':
        decrypted_version.insert(0, placeholder_decrypted_version)
        decrypted_version.config(fg="gray")


def erase_encrypted_version(event=None):
    if encrypted_version.get() == placeholder_encrypted_version:
        encrypted_version.delete(0, 'end')
        encrypted_version.config(fg="black")


def add_encrypted_version(event=None):
    if encrypted_version.get() == '':
        encrypted_version.insert(0, placeholder_encrypted_version)
        encrypted_version.config(fg="gray")

def Switch():
    global switched
    if switched == True:
        decrypted_version.place_forget()
        encrypted_version.place_forget()
        decrypted_version.place(x=80, y=180)
        encrypted_version.place(x=300, y=180)
        switched = False
    elif switched == False:
        decrypted_version.place_forget()
        encrypted_version.place_forget()
        decrypted_version.place(x=300, y=180)
        encrypted_version.place(x=80, y=180)
        switched = True



decrypted_version = Entry(root)
add_decrypted_version()
decrypted_version.bind('<FocusIn>', erase_decrypted_version)
decrypted_version.bind('<FocusOut>', add_decrypted_version)

encrypted_version = Entry(root)
add_encrypted_version()
encrypted_version.bind('<FocusIn>', erase_encrypted_version)
encrypted_version.bind('<FocusOut>', add_encrypted_version)

enter_key = Entry(root)
add_enter_key()
enter_key.bind('<FocusIn>', erase_enter_key)
enter_key.bind('<FocusOut>', add_enter_key)


switch_button = Button(root, text='⇆', command=Switch, width=2)

caesar_cipher()
root.mainloop()