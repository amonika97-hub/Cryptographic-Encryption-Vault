# 🔐 Cryptographic Encryption Vault

A secure Python-based directory encryption tool that recursively encrypts and decrypts files using AES-256-GCM with a master passphrase.

## 🎯 Objective

Build a multi-file directory encryption tool with secure key management practices. The vault can recursively scan directories, encrypt files, and restore them without data corruption.

## ✨ Features

* Recursively scans directories for files
* AES-256-GCM authenticated encryption
* PBKDF2-HMAC-SHA256 key derivation
* Master passphrase-based encryption
* Secure random salt and nonce generation
* Key-derivation metadata backup
* Supports multiple files in a directory
* Decrypts and restores original files
* Detects failed or corrupted decryption

## 🛠️ Technologies Used

* Python 3
* Cryptography library
* AES-256-GCM
* PBKDF2-HMAC-SHA256
* JSON

## 📦 Installation

Install the required Python library:

```bash
pip install cryptography
```

## ▶️ How to Run

Run the vault script:

```bash
python cryptographic_vault.py
```

The program provides three options:

```text
1. Encrypt Directory
2. Decrypt Directory
3. Exit
```

### 🔐 Encrypt a Directory

Select option `1` and enter the directory path.

Example:

```text
Enter your choice: 1
Enter directory path: test_vault
Enter master passphrase:
```

The files are encrypted and saved with the `.vault` extension.

### 🔓 Decrypt a Directory

Select option `2` and enter the encrypted directory path.

Example:

```text
Enter your choice: 2
Enter encrypted directory path: test_vault
Enter master passphrase:
```

The original files are restored after successful authentication.

## 🔑 Key Management

The tool generates `key_backup.json`, which stores the salt and key-derivation metadata required to recreate the encryption key from the master passphrase.

The master passphrase itself is never stored in the backup file.

## 🧪 Testing

The tool was tested using a sample directory containing:

```text
test_vault/
├── file1.txt
└── file2.txt
```

### Encryption Test

```text
=== Encryption Started ===
Encrypted: file1.txt
Encrypted: file2.txt

Directory encryption completed successfully.
```

### Decryption Test

```text
=== Decryption Started ===
Decrypted: file1.txt
Decrypted: file2.txt

Directory decryption completed.
```

The decrypted files were opened and verified to contain their original contents.

## 📸 Execution Proof

Execution screenshots demonstrate:

1. Successful directory encryption
2. Successful directory decryption
3. Restoration of the original files without data corruption

## 🔒 Security Notes

* AES-GCM provides both confidentiality and integrity protection.
* A unique random nonce is generated for each encrypted file.
* PBKDF2 is used to derive a 256-bit encryption key from the master passphrase.
* The master passphrase is not written to disk.

## 👩‍💻 Project

**Cryptographic Encryption Vault**

Built using Python for secure multi-file directory encryption and restoration.
