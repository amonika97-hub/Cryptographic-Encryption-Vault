import os
import json
import base64
import getpass
import shutil
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


VAULT_EXTENSION = ".vault"
KEY_BACKUP_FILE = "key_backup.json"
ITERATIONS = 600_000


def derive_key(password, salt):
    """Derive a 256-bit AES key from the master passphrase."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode("utf-8"))


def create_key_backup(salt):
    """Create a backup containing non-secret key-derivation metadata."""
    backup = {
        "algorithm": "AES-256-GCM",
        "key_derivation": "PBKDF2-HMAC-SHA256",
        "iterations": ITERATIONS,
        "salt": base64.b64encode(salt).decode("utf-8"),
    }

    with open(KEY_BACKUP_FILE, "w", encoding="utf-8") as file:
        json.dump(backup, file, indent=4)

    print(f"Key backup created: {KEY_BACKUP_FILE}")


def encrypt_file(file_path, key, root_directory):
    """Encrypt one file and preserve its relative path."""
    file_path = Path(file_path)
    root_directory = Path(root_directory)

    relative_path = file_path.relative_to(root_directory)
    output_path = file_path.with_name(file_path.name + VAULT_EXTENSION)

    with open(file_path, "rb") as file:
        plaintext = file.read()

    nonce = os.urandom(12)
    aesgcm = AESGCM(key)

    ciphertext = aesgcm.encrypt(nonce, plaintext, None)

    with open(output_path, "wb") as file:
        file.write(nonce)
        file.write(ciphertext)

    file_path.unlink()

    print(f"Encrypted: {relative_path}")


def encrypt_directory(directory, password):
    """Recursively encrypt all files in a directory."""
    directory = Path(directory)

    if not directory.is_dir():
        print("Error: Directory does not exist.")
        return

    salt = os.urandom(16)
    key = derive_key(password, salt)

    create_key_backup(salt)

    files = [
        path for path in directory.rglob("*")
        if path.is_file()
        and path.name != KEY_BACKUP_FILE
        and not path.name.endswith(VAULT_EXTENSION)
    ]

    if not files:
        print("No files found to encrypt.")
        return

    print("\n=== Encryption Started ===")

    for file_path in files:
        encrypt_file(file_path, key, directory)

    print("\nDirectory encryption completed successfully.")


def decrypt_file(file_path, key, output_path):
    """Decrypt one encrypted file."""
    with open(file_path, "rb") as file:
        data = file.read()

    nonce = data[:12]
    ciphertext = data[12:]

    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    with open(output_path, "wb") as file:
        file.write(plaintext)


def decrypt_directory(directory, password):
    """Recursively decrypt all .vault files."""
    directory = Path(directory)

    backup_path = Path(KEY_BACKUP_FILE)

    if not backup_path.exists():
        print("Error: key_backup.json not found.")
        return

    with open(backup_path, "r", encoding="utf-8") as file:
        backup = json.load(file)

    salt = base64.b64decode(backup["salt"])
    key = derive_key(password, salt)

    encrypted_files = list(directory.rglob(f"*{VAULT_EXTENSION}"))

    if not encrypted_files:
        print("No encrypted files found.")
        return

    print("\n=== Decryption Started ===")

    for encrypted_file in encrypted_files:
        original_name = encrypted_file.name[:-len(VAULT_EXTENSION)]
        output_path = encrypted_file.with_name(original_name)

        try:
            decrypt_file(encrypted_file, key, output_path)
            encrypted_file.unlink()

            print(f"Decrypted: {output_path.relative_to(directory)}")

        except Exception:
            print(
                f"Failed to decrypt: "
                f"{encrypted_file.relative_to(directory)}"
            )

    print("\nDirectory decryption completed.")


def main():
    print("=" * 45)
    print("     CRYPTOGRAPHIC ENCRYPTION VAULT")
    print("=" * 45)

    print("\n1. Encrypt Directory")
    print("2. Decrypt Directory")
    print("3. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        directory = input("Enter directory path: ").strip()
        password = getpass.getpass("Enter master passphrase: ")

        encrypt_directory(directory, password)

    elif choice == "2":
        directory = input("Enter encrypted directory path: ").strip()
        password = getpass.getpass("Enter master passphrase: ")

        decrypt_directory(directory, password)

    elif choice == "3":
        print("Exiting...")

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()