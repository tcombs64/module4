from auth import login
from crypto_utils import sha256_hash, encrypt_aes, decrypt_aes
from Crypto.Random import get_random_bytes
import getpass

print("=== SECURE APP ===")

username = input("Username: ")
password = getpass.getpass("Password: ")
role = login(username, password)

if not role:
    print("Login failed.")
    exit()

print(f"Login successful. Role: {role}")
print("1. Enter message\n2. Load from file")
choice = input("Choice: ")

if choice == "1":
    msg = input("Enter your message: ")
else:
    with open("test_inputs/sample.txt", "r") as f:
        msg = f.read()

print("Original Message:", msg)
msg_hash = sha256_hash(msg)
print("SHA-256 Hash:", msg_hash)

# Generate AES key (simulate high entropy)
key = get_random_bytes(16)
encrypted = encrypt_aes(msg, key)
print("Encrypted Message:", encrypted)

decrypted = decrypt_aes(encrypted, key)
print("Decrypted Message:", decrypted)

if sha256_hash(decrypted) == msg_hash:
    print("✅ Integrity verified.")
else:
    print("❌ Integrity failed.")
