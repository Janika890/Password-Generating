import random

def generate_password(length=12):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

with open("MyPassword.txt", "a", encoding="utf-8") as fajl:
        fajl.write(generate_password() + "\n")
if __name__ == "__main__":
    print("Generated password and saved to jelszavaim.txt")