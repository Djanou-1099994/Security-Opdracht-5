from pydoc import plaintext
from tkinter import *
import cryptography
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

root = Tk()

root.title("Cryptography")
root.geometry("600x360")

placeholder_decrypted_version = 'Decrypted word'
placeholder_encrypted_version = 'Encrypted word'
placeholder_enter_key = 'Key'
placeholder_enter_iv = 'iv'

root.bind("<1>", lambda e: e.widget.focus_set())

def cryptofy():
    encrypted_version.delete(0, 'end')
    decrypted_version.delete(0, 'end')
    enter_key.delete(0, 'end')
    enter_iv.delete(0, 'end')
    add_entry()
    decrypted_version.place(x=80, y=180)
    encrypted_version.place(x=300, y=180)
    switch_button.place(x=250, y=180)
    enter_key.place(x=80, y=120)
    enter_iv.place(x=80, y=150)
    gen_key_button.place(x=80, y=90)
    translate_button.place(x=230, y=210)

def erase_entry(event=None):
    has_focus = root.focus_get()
    if enter_key.get() == placeholder_enter_key and has_focus == enter_key:
        enter_key.delete(0, 'end')
        enter_key.config(fg="black")
    if enter_iv.get() == placeholder_enter_iv and has_focus == enter_iv:
        enter_iv.delete(0, 'end')
        enter_iv.config(fg="black")
    if decrypted_version.get() == placeholder_decrypted_version and has_focus == decrypted_version:
        decrypted_version.delete(0, 'end')
        decrypted_version.config(fg="black")
    if encrypted_version.get() == placeholder_encrypted_version and has_focus == encrypted_version:
        encrypted_version.delete(0, 'end')
        encrypted_version.config(fg="black")

def add_entry(event=None):
    if enter_key.get() == '':
        enter_key.insert(0, placeholder_enter_key)
        enter_key.config(fg="gray")
    if enter_iv.get() == '':
        enter_iv.insert(0, placeholder_enter_iv)
        enter_iv.config(fg="gray")
    if decrypted_version.get() == '':
        decrypted_version.insert(0, placeholder_decrypted_version)
        decrypted_version.config(fg="gray")
    if encrypted_version.get() == '':
        encrypted_version.insert(0, placeholder_encrypted_version)
        encrypted_version.config(fg="gray")

class Buttons:
    def __init__(self):
        self.switched = False

    @staticmethod
    def gen_key():
        key = os.urandom(32)
        string_key = key.hex()
        iv = os.urandom(16)
        string_iv = iv.hex()
        enter_key.delete(0, 'end')
        enter_iv.delete(0, 'end')
        enter_key.config(fg="black")
        enter_iv.config(fg="black")
        enter_key.insert(0, string_key)
        enter_iv.insert(0, string_iv)

    def translate(self):
        key = enter_key.get()
        key_text = bytes.fromhex(key)
        iv = enter_iv.get()
        iv_text = bytes.fromhex(iv)
        if self.switched:
            data = encrypted_version.get()
            ciphertext = bytes.fromhex(data)
            # Decrypt the data
            cipher = Cipher(algorithms.AES(key_text), modes.CBC(iv_text), backend=default_backend())
            decryptor = cipher.decryptor()
            padded_data = decryptor.update(ciphertext) + decryptor.finalize()

            # Remove padding
            unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
            byte_text = unpadder.update(padded_data) + unpadder.finalize()
            plaintext = byte_text.decode('utf-8')
            decrypted_version.delete(0, 'end')
            decrypted_version.config(fg='black')
            decrypted_version.insert(0, plaintext)
        else:
            data = decrypted_version.get()
            byte_data = data.encode('utf-8')

            # Pad the data to ensure it's a multiple of the block size (16 bytes for AES)
            padder = padding.PKCS7(algorithms.AES.block_size).padder()
            padded_data = padder.update(byte_data) + padder.finalize()

            # Encrypt the data
            cipher = Cipher(algorithms.AES(key_text), modes.CBC(iv_text), backend=default_backend())
            encryptor = cipher.encryptor()
            ciphertext = encryptor.update(padded_data) + encryptor.finalize()
            encrypted_version.delete(0, 'end')
            encrypted_version.config(fg='black')
            encrypted_version.insert(0, ciphertext.hex())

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
decrypted_version.bind('<FocusIn>', erase_entry)
decrypted_version.bind('<FocusOut>', add_entry)

encrypted_version = Entry(root)
encrypted_version.bind('<FocusIn>', erase_entry)
encrypted_version.bind('<FocusOut>', add_entry)

enter_key = Entry(root)
enter_key.bind('<FocusIn>', erase_entry)
enter_key.bind('<FocusOut>', add_entry)

enter_iv = Entry(root)
enter_iv.bind('<FocusIn>', erase_entry)
enter_iv.bind('<FocusOut>', add_entry)

add_entry()

translate_button = Button(root, text='Translate', command=buttons.translate)

switch_button = Button(root, text='⇆', command=buttons.switch, width=2)

gen_key_button = Button(root, text='Generate key and iv', command=buttons.gen_key)

cryptofy()
root.mainloop()