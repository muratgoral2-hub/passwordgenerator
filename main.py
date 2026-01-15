import tkinter as tk
from PIL import Image, ImageTk
import secrets
import string


def strong_password(
    length=12,
    use_upper=True,
    use_lower=True,
    use_digits=True,
    use_symbols=True
):
    symbols = "!@#$%^&*_-"
    char_pool = ""

    if use_upper:
        char_pool += string.ascii_uppercase
    if use_lower:
        char_pool += string.ascii_lowercase
    if use_digits:
        char_pool += string.digits
    if use_symbols:
        char_pool += symbols

    if not char_pool:
        raise ValueError("At least one character set must be selected")

    password = []

    if use_upper:
        password.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        password.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        password.append(secrets.choice(string.digits))
    if use_symbols:
        password.append(secrets.choice(symbols))

    while len(password) < length:
        password.append(secrets.choice(char_pool))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def generate_password():
    entry_password.delete(0, tk.END)
    entry_password.insert(0, strong_password())


def save_password():
    with open("password.txt", "a", encoding="utf-8") as f:
        f.write(f"{entry_website.get()} | {entry_email.get()} | {entry_password.get()}\n")


window = tk.Tk()
window.title("Password Manager")
window.geometry("650x450")
window.resizable(False, False)

window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=3)
window.columnconfigure(2, weight=1)

canvas = tk.Canvas(window, width=200, height=200, bg="white", highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=3, pady=20)

image = Image.open("logo.png").resize((200, 200))
tk_image = ImageTk.PhotoImage(image)
canvas.image = tk_image
canvas.create_image(0, 0, anchor="nw", image=tk_image)

tk.Label(window, text="Website:").grid(row=1, column=0, sticky="e", padx=10, pady=8)
entry_website = tk.Entry(window, width=45)
entry_website.grid(row=1, column=1, sticky="w", padx=10, pady=8)

tk.Label(window, text="Email / Username:").grid(row=2, column=0, sticky="e", padx=10, pady=8)
entry_email = tk.Entry(window, width=45)
entry_email.grid(row=2, column=1, sticky="w", padx=10, pady=8)

tk.Label(window, text="Password:").grid(row=3, column=0, sticky="e", padx=10, pady=8)
entry_password = tk.Entry(window, width=30)
entry_password.grid(row=3, column=1, sticky="w", padx=10, pady=8)

button_generate = tk.Button(window, text="Generate Password", command=generate_password)
button_generate.grid(row=3, column=2, padx=10, pady=8, sticky="w")

button_add = tk.Button(window, text="Add Password", width=40, command=save_password)
button_add.grid(row=4, column=0, columnspan=3, pady=20)

window.mainloop()
