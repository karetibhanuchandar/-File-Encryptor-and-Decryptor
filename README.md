File Encryptor & Decryptor 🔐

A simple and secure Python-based tool to encrypt and decrypt files using the cryptography (Fernet) library. This project demonstrates how data can be safely protected using symmetric key encryption.

🚀 Features

🔑 Generate and store a secure encryption key

🔒 Encrypt any file using that key

🔓 Decrypt encrypted files back to readable format

🧾 Clean menu-driven command-line interface

🛡️ Error handling & safe processing

🛠️ Technologies Used

Python 3.x

cryptography (Fernet)

Secure symmetric key encryption

📦 Installation
1️⃣ Install dependencies
pip install cryptography

▶️ Running the Program
python main.py

📘 Usage Guide
🔑 Generate Key

Choose option 1

Enter file name (e.g., mykey)

Key is saved as mykey.key

🔒 Encrypt File

Choose option 2

Enter file name to encrypt

Enter output encrypted filename

Encrypted data saved as <name>.txt

🔓 Decrypt File

Choose option 3

Enter encrypted file name

Enter output filename for decrypted content

Output saved as <name>.txt

📂 Project Structure
|-- main.py
|-- README.md
|-- .gitignore
|-- sample_files/

⚠️ Security Notes

Never upload your actual .key files to GitHub.

Add these to .gitignore:

*.key
*.txt


Use only sample/testing files when pushing to GitHub.

💡 Why This Project?

This tool demonstrates:

Practical use of encryption

Cryptography fundamentals

Error handling in real applications

Menu-driven Python programs

Perfect to showcase in job applications, internships, or coding portfolio.

🤝 Contributing

Pull requests are welcome! If you want improvements or new features, feel free to open an issue.