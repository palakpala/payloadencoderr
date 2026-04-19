import tkinter as tk
from tkinter import ttk

from encoder.base64_encoder import encode_base64
from encoder.xor_encoder import xor_encode
from encoder.rot13_encoder import rot13_encode

from obfuscator.string_obfuscator import random_insertion, split_and_join, escape_obfuscation
from evasion.detector import detect


def run_tool():
    payload = payload_var.get()
    method = encoding_var.get()

    if not payload:
        return

    # Encoding
    if method == "Base64":
        encoded = encode_base64(payload)
    elif method == "XOR":
        encoded = xor_encode(payload, key_var.get())
    elif method == "ROT13":
        encoded = rot13_encode(payload)
    else:
        return

    # Obfuscation
    obf1 = random_insertion(encoded)
    obf2 = split_and_join(encoded)
    obf3 = escape_obfuscation(encoded)

    # Detection
    original = detect(payload)

    result_box.delete("1.0", tk.END)

    # Better formatted output
    result_box.insert(tk.END, "RESULT SUMMARY\n", "title")
    result_box.insert(tk.END, "-"*40 + "\n\n")

    result_box.insert(tk.END, "Original Payload: ", "label")
    result_box.insert(tk.END, "DETECTED ❌\n\n" if original else "BYPASSED ✅\n\n",
                      "red" if original else "green")

    for name, val in {
        "Random Insertion": detect(obf1),
        "Split & Join": detect(obf2),
        "Escape Sequence": detect(obf3)
    }.items():
        result_box.insert(tk.END, f"{name}: ", "label")
        result_box.insert(tk.END,
                          "DETECTED ❌\n" if val else "BYPASSED ✅\n",
                          "red" if val else "green")


# WINDOW
root = tk.Tk()
root.title("Payload Encoder")
root.geometry("850x600")
root.configure(bg="#111827")

# STYLE
style = ttk.Style()
style.theme_use("clam")

style.configure("TLabel", background="#111827", foreground="white", font=("Segoe UI", 10))
style.configure("TEntry", padding=5)
style.configure("TCombobox", padding=5)

# HEADER
tk.Label(root,
         text="Payload Encoder & Obfuscation Framework",
         bg="#111827",
         fg="#22c55e",
         font=("Segoe UI", 18, "bold")).pack(pady=20)

# FORM FRAME
form = tk.Frame(root, bg="#1f2937", bd=0)
form.pack(padx=40, pady=10, fill="x")

# VARIABLES
payload_var = tk.StringVar()
encoding_var = tk.StringVar()
key_var = tk.StringVar()

# INPUTS
ttk.Label(form, text="Payload").grid(row=0, column=0, sticky="w", pady=10)
ttk.Entry(form, textvariable=payload_var, width=50).grid(row=0, column=1)

ttk.Label(form, text="Encoding").grid(row=1, column=0, sticky="w", pady=10)
ttk.Combobox(form, textvariable=encoding_var,
             values=["Base64", "XOR", "ROT13"], width=47).grid(row=1, column=1)

ttk.Label(form, text="XOR Key").grid(row=2, column=0, sticky="w", pady=10)
ttk.Entry(form, textvariable=key_var, width=50).grid(row=2, column=1)

# BUTTON
tk.Button(root,
          text="RUN ANALYSIS",
          bg="#22c55e",
          fg="black",
          font=("Segoe UI", 10, "bold"),
          padx=15,
          pady=8,
          command=run_tool).pack(pady=20)

# OUTPUT BOX (IMPROVED)
result_box = tk.Text(root,
                     bg="#020617",
                     fg="white",
                     font=("Consolas", 11),
                     bd=0)
result_box.pack(expand=True, fill="both", padx=30, pady=10)

# TAGS (COLOR SYSTEM)
result_box.tag_config("green", foreground="#22c55e")
result_box.tag_config("red", foreground="#ef4444")
result_box.tag_config("label", foreground="#9ca3af")
result_box.tag_config("title", foreground="#60a5fa", font=("Consolas", 12, "bold"))

root.mainloop()