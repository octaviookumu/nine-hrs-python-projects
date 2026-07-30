from cryptography.fernet import Fernet
import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

"""
def write_key():
  key = Fernet.generate_key()
  with open("key.key", 'wb') as key_file:
    key_file.write(key)
    """


def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key


master_pwd = input("What is the master password? ")

# 1. Fetch your base key file bytes
file_key = load_key()

# 2. Securely derive a valid 32-byte Fernet key using PBKDF2
kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=32,
    salt=file_key,  # Uses your key file as a unique salt
    iterations=480000,
)
# Mixes the master password with the file key to output exactly 32 bytes
derived_key = base64.urlsafe_b64encode(kdf.derive(master_pwd.encode()))

# 3. Correctly initialize the encryption module
fer = Fernet(derived_key)


def view():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            data = line.rstrip()  # strip off the \n

            # FIX: Skip line if it's completely empty or missing the "|" delimiter
            if not data or "|" not in data:
                continue

            user, passwd = data.split("|")

            # Clean up the output by decoding decrypted bytes to a readable string
            decrypted_password = fer.decrypt(passwd.encode()).decode()
            print("User:", user, "| Password:", decrypted_password)


def add():
    name = input("Account name: ")
    pwd = input("Password: ")

    # create/open a file and add this password
    with open("passwords.txt", "a") as f:  # with closes the file automatically
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input(
        "Would you like to add a new password or view existing ones (view, add), press q to quit? "
    ).lower()
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode")
        continue
