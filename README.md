# Secure App: Crypto + Access Control

## Features

- User login with roles (admin/user)
- SHA-256 hashing of messages/files
- AES encryption/decryption (with integrity check)
- Demonstrates CIA Triad

## CIA Triad Explained

- **Confidentiality**: AES ensures only key holders can read the data.
- **Integrity**: SHA-256 ensures data hasn't been changed.
- **Availability**: Simple CLI interface keeps it accessible.

## Entropy & Key Generation

- AES keys are generated using `get_random_bytes()` ensuring high entropy and unpredictability.
- IV (nonce) is also generated randomly to avoid replay attacks.

## How to Run

```bash
pip install -r requirements.txt
python app.py
