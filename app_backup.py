
import tkinter as tk
from tkinter import messagebox
import string
import secrets


def generate_password():
    try:
        length = int(length_entry.get())
        level = level_var.get()

        if length < 4 or length > 128:
            messagebox.showerror(
                "Error", "Password length must be between 4 and 128"
            )
            return

        selected_chars = ""
        required = []

        if upper_var.get():
            selected_chars += string.ascii_uppercase
            required.append(secrets.choice(string.ascii_uppercase))

        if lower_var.get():
            selected_chars += string.ascii_lowercase
            required.append(secrets.choice(string.ascii_lowercase))

        if number_var.get():
            selected_chars += string.digits
            required.append(secrets.choice(string.digits))

        if symbol_var.get():
            selected_chars += string.punctuation
            required.append(secrets.choice(string.punctuation))

        if not selected_chars:
            messagebox.showerror(
                "Error", "Select at least one character type"
            )
            return

        if length < len(required):
            messagebox.showerror(
                "Error", "Increase the password length"
            )
            return

        password = required + [
            secrets.choice(selected_chars)
            for _ in range(length - len(required))
        ]

        secrets.SystemRandom().shuffle(password)
        password = "".join(password)

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

        strength_label.config(
            text="Password Level: " + level
        )

        length_label.config(
            text="Password Length: " + str(length)
        )

    except ValueError:
        messagebox.showerror(
            "Error", "Please enter a valid password length"
        )


def copy_password():
    password = result_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo("Copied", "Password copied successfully!")


root = tk.Tk()
root.title("Random Password Generator")
root.geometry("420x590")
root.resizable(False, False)
root.configure(bg="#20232a")


title = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 18, "bold"),
    bg="#20232a",
    fg="white"
)
title.pack(pady=20)


tk.Label(
    root,
    text="Select Password Level",
    bg="#20232a",
    fg="white",
    font=("Arial", 11)
).pack()

level_var = tk.StringVar(value="Medium")

level_menu = tk.OptionMenu(
    root,
    level_var,
    "Easy",
    "Medium",
    "Tough"
)
level_menu.pack(pady=8)


tk.Label(
    root,
    text="Enter Password Length (4-128)",
    bg="#20232a",
    fg="white",
    font=("Arial", 11)
).pack(pady=5)

length_entry = tk.Entry(
    root,
    justify="center",
    font=("Arial", 14)
)
length_entry.insert(0, "10")
length_entry.pack(pady=5)


upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)


tk.Label(
    root,
    text="Character Options",
    bg="#20232a",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=8)


options = [
    ("Uppercase (A-Z)", upper_var),
    ("Lowercase (a-z)", lower_var),
    ("Numbers (0-9)", number_var),
    ("Symbols (!@#)", symbol_var)
]

for text, variable in options:
    tk.Checkbutton(
        root,
        text=text,
        variable=variable,
        bg="#20232a",
        fg="white",
        selectcolor="#20232a",
        activebackground="#20232a",
        activeforeground="white"
    ).pack(anchor="w", padx=120)


tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=18)


result_entry = tk.Entry(
    root,
    justify="center",
    font=("Arial", 12),
    width=32
)
result_entry.pack(pady=5)


tk.Button(
    root,
    text="Copy Password",
    command=copy_password
).pack(pady=10)


length_label = tk.Label(
    root,
    text="Password Length: -",
    bg="#20232a",
    fg="white"
)
length_label.pack(pady=5)


strength_label = tk.Label(
    root,
    text="Password Level: -",
    bg="#20232a",
    fg="white",
    font=("Arial", 11, "bold")
)
strength_label.pack(pady=5)


root.mainloop()
