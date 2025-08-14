# Password Manager (Web, Flask)

#### Video Demo: https://youtu.be/Pu3_axLSm-U

#### Description:
This is a minimal browser-based password manager built with Flask, featuring full CRUD (Create, Read, Update, Delete) operations and an integrated password generator. It encrypts stored passwords using Fernet (AES128-CBC + HMAC) to ensure data security.

The application provides:
- A clean web interface to add, view, update, delete, and search stored passwords.
- Strong password generation with customizable length and character set.
- Clipboard copy functionality for quick use of stored passwords.
- Encrypted storage with a local key file for security.

Passwords and the encryption key are stored locally by default (`vault.json` and `secret.key`), but paths can be customized via environment variables `DATA_FILE` and `KEY_FILE`.

---

## Quickstart

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

---

## How it works
- **Encryption**: All stored passwords are encrypted using Fernet symmetric encryption (AES128-CBC + HMAC).
- **Key Management**: On first run, the app generates a `secret.key` file containing the encryption key. This must be kept safe; anyone with the key and vault file can decrypt your passwords.
- **Storage**: Passwords are stored in `vault.json` as encrypted strings.
- **Password Generation**: A secure random password generator is built in, allowing the user to generate strong passwords of a chosen length.
- **Search & CRUD**: Users can search saved sites and perform Create, Read, Update, and Delete actions from the web UI.

---

## Environment Variables
- `DATA_FILE` — Path to the JSON file storing encrypted passwords.
- `KEY_FILE` — Path to the encryption key file.

---

## Security Notes
- Use HTTPS in production to protect data in transit.
- Store the encryption key securely (e.g., in a password manager, environment variable, or secure key management service).
- Consider adding authentication before deploying to the internet.

---
