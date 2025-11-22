from cryptography.fernet import Fernet
import os
import sys

def generate_key():
    key = Fernet.generate_key()
    k_file = input("Enter file to save key (without extension): ").strip()
    if not k_file:
        print("No file name provided. Aborting key generation.")
        return
    path = f"{k_file}.key"
    if os.path.exists(path):
        confirm = input(f"{path} exists. Overwrite? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Aborted key save.")
            return
    with open(path, 'wb') as key_file:
        key_file.write(key)
    print(f"Key saved successfully at: {path}")

def load_key():
    key_file = input("Enter the key file name to load key (without extension): ").strip()
    if not key_file:
        raise FileNotFoundError("No key file name provided.")
    path = f'{key_file}.key'
    if not os.path.exists(path):
        raise FileNotFoundError(f"Key file not found: {path}")
    with open(path, 'rb') as f:
        return f.read()
                
def encrypt_file(input_path):
    if not os.path.exists(input_path):
        print(f"Input file not found: {input_path}")
        return
    try:
        key = load_key()
    except FileNotFoundError as e:
        print(e)
        return
    fernet = Fernet(key)
    with open(input_path, 'rb') as file:
        f_data = file.read()

    encrypted_data = fernet.encrypt(f_data)

    out_name = input("Enter the file name to save encrypted data (without extension): ").strip()
    if not out_name:
        print("No output file name provided. Aborting.")
        return
    out_path = f"{out_name}.enc"
    if os.path.exists(out_path):
        confirm = input(f"{out_path} exists. Overwrite? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Aborted saving encrypted file.")
            return
    with open(out_path, 'wb') as file:
        file.write(encrypted_data)
    print(f"Encrypted data saved to: {out_path}")

def decrypt_file(input_path):
    if not os.path.exists(input_path):
        print(f"Input file not found: {input_path}")
        return
    try:
        key = load_key()
    except FileNotFoundError as e:
        print(e)
        return
    fernet = Fernet(key)
    with open(input_path, 'rb') as file:
        data = file.read()

    try:
        decrypted_data = fernet.decrypt(data)
    except Exception as e:
        print(f"Decryption failed: {e}")
        return

    out_name = input("Enter file name to save decrypted data (without extension): ").strip()
    if not out_name:
        print("No output file name provided. Aborting.")
        return
    out_path = f"{out_name}.txt"
    if os.path.exists(out_path):
        confirm = input(f"{out_path} exists. Overwrite? (y/N): ").strip().lower()
        if confirm != 'y':
            print("Aborted saving decrypted file.")
            return
    with open(out_path, 'wb') as file:
        file.write(decrypted_data)
    print(f"Plain text data saved at file: {out_path}")

def main():
    while True:
        print('\n------> Welcome to File Encryptor and Decryptor <------\n')
        print("1. Generate Key")
        print("2. Encrypt File")
        print("3. Decrypt File")
        print("4. Exit\n")

        choice = input("Enter your choice : ").strip()

        if choice == '1':   
            generate_key()
        elif choice == '2':
            file_name = input("Enter the name of the file to encrypt: ").strip()
            if file_name:
                encrypt_file(file_name)
        elif choice == '3':
            file_name = input("Enter the name of the file to decrypt: ").strip()
            if file_name:
                decrypt_file(file_name)
        elif choice == '4':
            print("Exiting.")
            sys.exit(0)
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()