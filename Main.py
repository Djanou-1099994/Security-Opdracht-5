from tkinter import *

root = Tk()

root.title("Cryptography")
root.geometry("600x360")

placeholder_decrypted_version = 'Decrypted word'
placeholder_encrypted_version = 'Encrypted word'
placeholder_enter_key = 'Key'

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
    translate_button.place(x=230, y=210)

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

class Buttons:
    def __init__(self):
        self.switched = False

    def translate(self):
        key = enter_key.get()
        if self.switched:
            decrypted_version.delete(0, 'end')
            decrypted_version.config(fg='black')
            decrypted_version.insert(0, "new_word")
        else:
            encrypted_version.delete(0, 'end')
            encrypted_version.config(fg='black')
            encrypted_version.insert(0, "new_word")

    def switch(self):
        if self.switched:
            decrypted_version.place_forget()
            encrypted_version.place_forget()
            decrypted_version.place(x=80, y=180)
            encrypted_version.place(x=300, y=180)
            self.switched = False
        elif not self.switched:
            decrypted_version.place_forget()
            encrypted_version.place_forget()
            decrypted_version.place(x=300, y=180)
            encrypted_version.place(x=80, y=180)
            self.switched = True


buttons = Buttons()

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

translate_button = Button(root, text='Translate', command=buttons.translate)

switch_button = Button(root, text='⇆', command=buttons.switch, width=2)

caesar_cipher()
root.mainloop()