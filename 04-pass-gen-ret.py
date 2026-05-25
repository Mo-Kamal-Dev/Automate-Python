import os
import random
import string
from cryptography.fernet import Fernet

# Config files
KEY_FILE = "secret_key.key"
PASSWORDS_FILE = "passwords.enc"

def generate_password(length=16):
    """Generate a strong random password """

    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars)for _ in range(length))

def load_or_create_key():

    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f :
            f.write(key)
        print(f" Created new encryption key: {KEY_FILE}")
        print(" BACK THIS FILE UP SAFELY ## Losing it means losing access to all passwords")

        return key
    
def save_password(site:str, password: str):
    """Encrypt and append site: password to the encrypted file"""

    key = load_or_create_key()
    fernet = Fernet(key)

    entry = f"{site}:{password}"
    encrypted = fernet.encrypt(entry.encode())

    mode = "ab" if os.path.exists(PASSWORDS_FILE) else "wb"
    with open(PASSWORDS_FILE, mode) as f:
        f.write(encrypted + b"\n")

    print(f" Saved password for {site}")

def list_all_passwords():
    """Decrypt and print all saved passwords"""
    if not os.path.exists(PASSWORDS_FILE):
        print("No passwords saved yet.")
        return
    if not os.path.exists(KEY_FILE):
        print("Encryption key not found. Cannot decrypt passwords.")
        return
    
    key = load_or_create_key()
    fernet = Fernet(key)

    print("\nSaved passwords:\n" + "-" * 40)

    with open(PASSWORDS_FILE,"rb") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                decrypted = fernet.decrypt(line).decode()
                site, pw = decrypted.split(":", 1)
                print(f"{site:20}: {pw}")
            except Exception:
                print("[error decrypting one entry - possibly wrong key or corrupted data]")

    print("-" * 40)

def get_password(site:str):
    """Retrive password for a specific site (case-insensitive search )"""
    if not os.path.exists(PASSWORDS_FILE) or not os.path.exists(KEY_FILE):
        print("No passwords or key found.")
        return None
    
    key = load_or_create_key()
    fernet = Fernet(key)

    site_lower = site.lower()
    found = False

    with open(PASSWORDS_FILE,"rb") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                decrypted = fernet.decrypt(line).decode()
                saved_site, pw = decrypted.split(":", 1)
                if saved_site.lower() == site_lower:
                    print(f" Password for {saved_site}:{pw}")
                    found = True
            except Exception:
                pass
    if not found:
        print(f"No password found for '{site}'")

#  Interactive Menu (run the script directly)

if __name__ == "__main__":
    print("Password Manager(Fernet encrypted)")
    print("Files used:")
    print(f"    * Key    :{KEY_FILE}")
    print(f"    * Storage: {PASSWORDS_FILE}")
    print("-" * 50)

    while True:
        print("\nWhat would you like to do?")
        print(" 1.Generate & Save new password")
        print(" 2. List all passwords")
        print(" 3. Retreive password for a site")
        print(" 4. Quit")

        choice = input("->").strip()

        if choice == "1":
            site = input("Enter site / Service name: ").strip()
            if not site:
                print("Site name required. ")
                continue
            length_str = input("Password length (default 16): ").strip()
            length = int(length_str) if length_str.isdigit() else 16
            pw = generate_password(length)
            print(f"Generated password: {pw}")
            save = input("Save this password [Y/n]: ").strip().lower()
            if save in ("","y","yes"):
                save_password(site,pw)
            else:
                print("Password not saved.")

        elif choice == "2":
            list_all_passwords()

        elif choice == "3":
            site = input("Enter site / service name: ").strip()
            if site:
                get_password(site)
            else:
                print("Site name required.")
            
        elif choice in ("4", "q","quit","exit"):
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try 1 - 4 .")
