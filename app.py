
import tkinter as tk
from tkinter import ttk, messagebox
import string
import secrets

from strength_analyzer import analyze_password
from breach_checker import check_password_breach
from ai_advisor import get_security_advice
from phishing_detector import check_url


root = tk.Tk()
root.title("SecureGen 2.0 - Security Toolkit")
root.geometry("850x650")
root.minsize(750, 550)
root.configure(bg="#151b2b")

style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook", background="#151b2b")
style.configure("TNotebook.Tab", padding=(15, 10))
style.configure("TFrame", background="#202a40")
style.configure(
    "TLabel",
    background="#202a40",
    foreground="white",
    font=("Arial", 11)
)
style.configure(
    "TButton",
    font=("Arial", 10, "bold"),
    padding=8
)


def make_label(parent, text, size=11, bold=False):
    return tk.Label(
        parent,
        text=text,
        bg="#202a40",
        fg="white",
        font=("Arial", size, "bold" if bold else "normal")
    )


def make_text(parent, height=8):
    box = tk.Text(
        parent,
        height=height,
        width=75,
        font=("Consolas", 10),
        bg="#111827",
        fg="#e5e7eb",
        insertbackground="white",
        wrap="word"
    )
    box.pack(pady=10, padx=20, fill="both", expand=True)
    return box


def show_text(widget, content):
    widget.config(state="normal")
    widget.delete("1.0", tk.END)
    widget.insert(tk.END, content)
    widget.config(state="disabled")


notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)


# TAB 1: PASSWORD GENERATOR

generator_tab = ttk.Frame(notebook)
notebook.add(generator_tab, text="Password Generator")

make_label(
    generator_tab,
    "Secure Password Generator",
    20,
    True
).pack(pady=20)

make_label(
    generator_tab,
    "Select Password Length (4-128)"
).pack()

length_entry = tk.Entry(
    generator_tab,
    font=("Arial", 13),
    justify="center"
)
length_entry.insert(0, "16")
length_entry.pack(pady=10)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

for text, variable in [
    ("Uppercase letters", upper_var),
    ("Lowercase letters", lower_var),
    ("Numbers", number_var),
    ("Special symbols", symbol_var)
]:
    tk.Checkbutton(
        generator_tab,
        text=text,
        variable=variable,
        bg="#202a40",
        fg="white",
        selectcolor="#151b2b",
        activebackground="#202a40",
        activeforeground="white",
        font=("Arial", 11)
    ).pack(anchor="center", pady=3)


password_entry = tk.Entry(
    generator_tab,
    font=("Arial", 14),
    justify="center",
    width=38
)
password_entry.pack(pady=15)


def generate_password():
    try:
        length = int(length_entry.get())

        if not 4 <= length <= 128:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Length",
            "Enter a length between 4 and 128."
        )
        return

    groups = []

    if upper_var.get():
        groups.append(string.ascii_uppercase)

    if lower_var.get():
        groups.append(string.ascii_lowercase)

    if number_var.get():
        groups.append(string.digits)

    if symbol_var.get():
        groups.append(string.punctuation)

    if not groups:
        messagebox.showerror(
            "Error",
            "Select at least one character type."
        )
        return

    if length < len(groups):
        messagebox.showerror(
            "Error",
            "Increase the length to include all selected types."
        )
        return

    chars = "".join(groups)

    password = [
        secrets.choice(group) for group in groups
    ]

    password += [
        secrets.choice(chars)
        for _ in range(length - len(password))
    ]

    secrets.SystemRandom().shuffle(password)
    password = "".join(password)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)


def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo("Copied", "Password copied!")


ttk.Button(
    generator_tab,
    text="Generate Password",
    command=generate_password
).pack(pady=8)

ttk.Button(
    generator_tab,
    text="Copy Password",
    command=copy_password
).pack(pady=5)


# TAB 2: SECURITY ANALYZER

analyzer_tab = ttk.Frame(notebook)
notebook.add(analyzer_tab, text="Security Analyzer")

make_label(
    analyzer_tab,
    "Password Security Analysis",
    18,
    True
).pack(pady=20)

analysis_entry = tk.Entry(
    analyzer_tab,
    font=("Arial", 13),
    width=35,
    show="*"
)
analysis_entry.pack(pady=10)

show_password_var = tk.BooleanVar(value=False)

def toggle_password():
    analysis_entry.config(
        show="" if show_password_var.get() else "*"
    )

tk.Checkbutton(
    analyzer_tab,
    text="Show password",
    variable=show_password_var,
    command=toggle_password,
    bg="#202a40",
    fg="white",
    selectcolor="#151b2b"
).pack()

analysis_output = make_text(analyzer_tab, 12)


def run_analysis():
    password = analysis_entry.get()

    if not password:
        messagebox.showerror("Error", "Enter a password.")
        return

    strength = analyze_password(password)
    advice = get_security_advice(password)

    result = (
        "PASSWORD STRENGTH ANALYSIS\n"
        "--------------------------\n"
        f"Strength: {strength['strength']}\n"
        f"Score: {strength['score']}/6\n\n"
        "IMPROVEMENTS\n"
        "------------\n"
    )

    result += "\n".join(
        "- " + item for item in strength["suggestions"]
    )

    result += (
        "\n\nSECURITY ADVISOR\n"
        "----------------\n"
        f"Risk: {advice['risk']}\n"
    )

    result += "\n".join(
        "- " + item for item in advice["advice"]
    )

    show_text(analysis_output, result)


def run_breach_check():
    password = analysis_entry.get()

    if not password:
        messagebox.showerror("Error", "Enter a password.")
        return

    result = check_password_breach(password)

    if result["breached"] is True:
        output = (
            "WARNING: PASSWORD FOUND IN BREACHES!\n"
            f"Exposure count: {result['count']:,}\n"
            "Do not use this password."
        )
    elif result["breached"] is False:
        output = (
            "No match found in the checked breach database.\n"
            "This does not guarantee the password is safe."
        )
    else:
        output = result["message"]

    show_text(analysis_output, output)


ttk.Button(
    analyzer_tab,
    text="Analyze Password",
    command=run_analysis
).pack(pady=5)

ttk.Button(
    analyzer_tab,
    text="Check Data Breaches",
    command=run_breach_check
).pack(pady=5)


# TAB 3: PHISHING DETECTOR

phishing_tab = ttk.Frame(notebook)
notebook.add(phishing_tab, text="Phishing Detector")

make_label(
    phishing_tab,
    "Website Safety Checker",
    18,
    True
).pack(pady=25)

make_label(
    phishing_tab,
    "Enter a website URL"
).pack()

url_entry = tk.Entry(
    phishing_tab,
    font=("Arial", 13),
    width=45
)
url_entry.pack(pady=15)

phishing_output = make_text(phishing_tab, 12)


def run_phishing_check():
    url = url_entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Enter a website URL.")
        return

    result = check_url(url)

    output = (
        "WEBSITE SECURITY REPORT\n"
        "-----------------------\n"
        f"Risk Level: {result['risk']}\n"
        f"Risk Score: {result['score']}\n\n"
        "DETECTION DETAILS\n"
        "-----------------\n"
    )

    output += "\n".join(
        "- " + item for item in result["reasons"]
    )

    output += (
        "\n\nNote: This is a heuristic assessment, "
        "not a verified safety verdict."
    )

    show_text(phishing_output, output)


ttk.Button(
    phishing_tab,
    text="Check Website",
    command=run_phishing_check
).pack(pady=5)


# FOOTER

footer = tk.Label(
    root,
    text="SecureGen 2.0 | Smart Password & Security Toolkit",
    bg="#151b2b",
    fg="#9ca3af",
    font=("Arial", 9)
)
footer.pack(pady=5)


root.mainloop()
