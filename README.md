# Security-Opdracht-5

## Instalatie
installeer de requirements
</br>
```pip install -r requirements.txt```
</br>
en run daarna main.py

## Hoe de app werkt
Gebruik de generate key knop om een key en iv te genereren als je er nog geen hebt. Voer vervolgens je plaintext
in bij decrypted word en klik 'translate' om het woord te vertalen. Als je een woord terug wilt vertalen moet
je eerst op de switch knop drukken waardoor encrypted word en decrypted word zullen omdraaien. Voer je key
en iv in en klik op 'translate' om het terug te vertalen.

## app specs
Voor het encryptiealgoritme heb ik gekozen voor aes-256, omdat dit betekent dat er een langere bit voor de 
key nodig is wat het veiliger maakt dan aes-128 of aes-192. Voor het sleutelbeheer had ik bedacht dat als de 
applicatie de sleutel opslaat het nooit echt veilig is. De sleutel kan namelijk niet gehasht worden omdat 
deze nodig is in zijn originele vorm om gebruikt te worden en als je applicatie dus gehackt wordt en de sleutels komen 
vrij dan heb je niks aan het versleutelen gehad. Daarom heb ik besloten om het sleutelbeheer bij de gebruiker
zelf te leggen. Hierdoor kan de gebruiker de tekst en sleutel op verschillende plekken bewaren en het zo veiliger
houden en kan de gebruiker zelf beslissen hoe de sleutel met anderen gedeeld wordt. Voor het genereren van de sleutel
wordt de secrets library gebruikt om een random 32-bit string te laten genereren.

## reflectie
Ik denk dat mijn applicatie zich goed verhoudt tot "Kerckhoffs's Principe". Aangezien ik de bewaring en verspreiding
van de sleutel bij de gebruiker heb gelegd wordt kan iedereen de code inzien zonder dat ze ooit achter de code of sleutel 
kunnen komen. De generatie van de sleutels is ook volledig random wat er voor zorgt dat deze niet ontfutselt kan worden 
uit de manier waarop een sleutel gegenereerd wordt. Als de sleutels dus goed geheimgehouden worden zou het niet mogelijk
moeten zijn om een versleuteld stuk tekst terug te zetten naar gewone tekst (tenzij je heel goed bent in gokken).

## Bronnen

Google AI:
</br>
search: 'how to use cryptography in python with aes-256'
</br>
AI response: 

To use AES-256 encryption and decryption in Python, you can rely on the cryptography library, which is modern, secure, and widely recommended. Below is a concise guide to implement AES-256 encryption and decryption:

1. Install the cryptography library
Run the following command to install the library:

Bash

Code kopiëren
pip install cryptography
2. Example Code for AES-256 Encryption and Decryption
Python

Code kopiëren
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

#### AES-256 requires a 32-byte key
key = os.urandom(32)  # Generate a random 256-bit key
iv = os.urandom(16)   # Generate a random 16-byte IV (Initialization Vector)

def encrypt(data, key, iv):
    # Pad the data to ensure it's a multiple of the block size (16 bytes for AES)
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(data) + padder.finalize()

    # Encrypt the data
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return ciphertext

def decrypt(ciphertext, key, iv):
    # Decrypt the data
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(ciphertext) + decryptor.finalize()

    # Remove padding
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()
    return data

#### Example usage
plaintext = b"Hello, AES-256 encryption!"
ciphertext = encrypt(plaintext, key, iv)
print("Ciphertext:", ciphertext)

decrypted_text = decrypt(ciphertext, key, iv)
print("Decrypted text:", decrypted_text.decode())
Explanation
Key and IV:

AES-256 requires a 32-byte key and a 16-byte IV.
Use os.urandom() to generate secure random values for both.
Padding:

AES operates on fixed-size blocks (16 bytes). If your data isn't a multiple of 16 bytes, padding is added using PKCS7.
Cipher:

The Cipher object is initialized with the AES algorithm, the CBC (Cipher Block Chaining) mode, and the key/IV.
Encryption/Decryption:

Use the encryptor() and decryptor() methods to process the data.
Security Notes
Key Management: Store the key securely (e.g., in a key management system). Never hardcode it in your code.
IV: Use a unique IV for every encryption operation to ensure security.
Library: Avoid outdated libraries like PyCrypto. Use modern libraries like cryptography.
This implementation is secure and suitable for most use cases requiring AES-256 encryption.

</br></br></br>

Search: 'python what does b"text" do?'
</br>
AI response: 
The Meaning of b in Python
1
2
3
In Python, the prefix b before a string literal indicates that the string is a byte string rather than a regular Unicode string. This means the content of the string is treated as a sequence of bytes, which is useful when working with binary data such as files, network protocols, or low-level data manipulation.

Key Differences Between Strings and Byte Strings

Strings (str): Represent text in a human-readable format and are Unicode by default in Python 3.

Byte Strings (bytes): Represent raw binary data and are prefixed with b. They are immutable sequences of bytes, where each byte is a value between 0 and 255.

Example:

#### Regular string
s = "Hello, World!"
print(type(s)) # Output: <class 'str'>

#### Byte string
bs = b"Hello, World!"
print(type(bs)) # Output: <class 'bytes'>
Kopiëren
Encoding and Decoding

To convert a string to bytes, you use encoding. To convert bytes back to a string, you use decoding.

Example:

#### Encoding a string to bytes
text = "Hello, Python!"
byte_data = text.encode('utf-8')
print(byte_data) # Output: b'Hello, Python!'

#### Decoding bytes back to a string
decoded_text = byte_data.decode('utf-8')
print(decoded_text) # Output: Hello, Python!
Kopiëren
Use Cases for Byte Strings

Binary File Handling: Byte strings are used when reading or writing binary files.

Network Communication: Data sent over sockets is often in byte format.

Hashing and Encryption: Algorithms like SHA-1 or MD5 work with byte data.

Example of writing bytes to a file:

with open("example.bin", "wb") as file:
file.write(b"This is binary data.")
Kopiëren
Important Considerations

Byte strings can only contain ASCII characters or byte values represented with escape sequences (e.g., \xFF).

You cannot directly concatenate a string (str) with a byte string (bytes). They must be explicitly converted.

Example of a TypeError:

#### Mixing str and bytes causes an error
print(b"Hello" + "World") # TypeError: can't concat bytes to str
Kopiëren
To fix this, convert one type to the other:

#### Correct way
print(b"Hello" + "World".encode()) # Output: b'HelloWorld'
Kopiëren
The b prefix is essential when working with binary data, ensuring clarity and compatibility in Python programs.
