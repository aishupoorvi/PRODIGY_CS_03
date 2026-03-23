import tkinter as tk
import re

def check():
    p = e.get()
    score = sum([
        len(p) >= 8,
        bool(re.search("[A-Z]", p)),
        bool(re.search("[a-z]", p)),
        bool(re.search("[0-9]", p)),
        bool(re.search("[!@#$%^&*]", p))
    ])

    if score == 5:
        r.config(text="Strong 💪", fg="green")
    elif score >= 3:
        r.config(text="Medium ⚠", fg="orange")
    else:
        r.config(text="Weak ❌", fg="red")

root = tk.Tk()
root.title("Password Checker")
root.geometry("300x200")

tk.Label(root, text="Enter Password").pack(pady=5)
e = tk.Entry(root, show="*", width=25)
e.pack(pady=5)

tk.Button(root, text="Check", command=check).pack(pady=5)

r = tk.Label(root, font=("Arial", 12, "bold"))
r.pack(pady=5)

root.mainloop()
