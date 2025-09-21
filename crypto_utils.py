from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import base64

def sha256_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

def encrypt_aes(plaintext, key):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode())
    return base64.b64encode(cipher.nonce + tag + ciphertext).decode()

def decrypt_aes(encoded_data, key):
    data = base64.b64decode(encoded_data.encode())
    nonce, tag, ciphertext = data[:16], data[16:32], data[32:]
    cipher = AES.new(key, AES.MODE_EAX, nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext.decode()
