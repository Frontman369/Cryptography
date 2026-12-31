from modules.hash import hash_file, verify_integrity
from modules.encryption import aes_ed, rsa_ed
from modules.password import check_strength, hash_pw, verify_password
from getpass import getpass

def menu():
    print("\nSelect Operation:")
    print("1. Hash file")
    print("2. Check file integrity")
    print("3. AES Encrypt/Decrypt")
    print("4. RSA Encrypt/Decrypt")
    print("5. Password Manager")
    print("0. Exit")
    print("Welcome, The CHOSEN ONE. You can use this, only if you believe what I believe, that is; PRIVACY, and Freedom!")

while True:
    menu()
    choice = input("Enter (0-5): ")
    
    if choice == "0":
        break
    
    elif choice == "1":
        file_path = input("Enter file path: ")
        print("\nSHA Hash file is:", hash_file(file_path))
    
    elif choice == "2":
        file_path1 = input("Enter file path 1: ")
        file_path2 = input("Enter file path 2: ")
        print(verify_integrity(file_path1, file_path2))
    
    elif choice == "3":
        message = input("Enter message: ")
        key, ciphertext, plaintext = aes_ed(message)
        print("AES Key: ", key)
        print("AES Ciphertext: ", ciphertext)
        print("AES Plaintext:", plaintext)
    
    elif choice == "4":
        message = input("Enter message: ")
        ciphertext, plaintext = rsa_ed(message)
        print("RSA message encrypted with a public key:", ciphertext)
        print("RSA message decrypted with a private key:", plaintext)
    
    elif choice == "5":
        while True:
            password1 = getpass("Enter a password to check strength: ")
            response, score = check_strength(password1)
            print(response)
            if score < 3:
                print("Please choose a stronger Password")
            else:
                break
        hashed_password = hash_pw(password1)
        print("Hashed Password:", hashed_password)
        attempt = getpass("Re-Enter the password to verify: ")
        print(verify_password(attempt, hashed_password))
    
    else:
        print("Invalid choice")
    
    # Wait for user to press Enter to return to menu
    input("\nPress Enter to return to the menu...")
