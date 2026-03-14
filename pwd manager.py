from cryptography.fernet import Fernet

def load_key():
    with open("key.key", "rb") as file:
        return file.read()


key = load_key()
fer = Fernet(key)

def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            if "|" not in data:
                continue  # skip invalid lines

            user, passw = data.split("|")

            try:
                decrypted_pwd = fer.decrypt(passw.encode()).decode()
            except Exception:
                decrypted_pwd = "[Invalid or corrupted password]"

            print(f"user: {user}\npassword: {decrypted_pwd}\n")

def add():
    name = input('account name: ')
    pwd = input("password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input("would you like add new password or " \
    "to view the existing passwords? (add or view) press q to quit. ")
    if mode == "q":
        break

    if mode == "view":
        view() 
    elif mode == "add":
        add()
    else:
        print("invalid choice.")
        continue