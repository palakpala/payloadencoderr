import customtkinter as ctk
import os

from encoder.base64_encoder import encode_base64
from encoder.xor_encoder import xor_encode
from encoder.rot13_encoder import rot13_encode

from obfuscator.string_obfuscator import random_insertion, split_and_join, escape_obfuscation
from evasion.detector import detect
from report.report_generator import generate_report_file


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


# 🔍 RUN ANALYSIS
def run_tool():
    payload = payload_entry.get()
    method = encoding_option.get()

    if not payload:
        result_box.configure(state="normal")
        result_box.delete("1.0", "end")
        result_box.insert("end", "⚠ Please enter payload")
        result_box.configure(state="disabled")
        return

    # Encoding
    if method == "Base64":
        encoded = encode_base64(payload)
    elif method == "XOR":
        encoded = xor_encode(payload, key_entry.get())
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

    results = {
        "Random Insertion": detect(obf1),
        "Split & Join": detect(obf2),
        "Escape Sequence": detect(obf3)
    }

    # 🧠 Find best technique
    best = None
    for k, v in results.items():
        if not v:
            best = k
            break

    # Output
    result_box.configure(state="normal")
    result_box.delete("1.0", "end")

    result_box.insert("end", "🔍 ANALYSIS RESULT\n\n")

    # BEFORE vs AFTER
    result_box.insert("end", f"BEFORE (Original): {'DETECTED ❌' if original else 'BYPASSED ✅'}\n")
    result_box.insert("end", f"AFTER (Obfuscation): {'BYPASSED ✅' if not original else 'CHECK BELOW'}\n\n")

    result_box.insert("end", "🧪 Obfuscation Results:\n")
    for k, v in results.items():
        result_box.insert("end", f"{k}: {'DETECTED ❌' if v else 'BYPASSED ✅'}\n")

    # BEST METHOD
    if best:
        result_box.insert("end", f"\n🏆 Best Technique: {best} (Bypassed Detection)\n")

    # FULL ENCODED
    result_box.insert("end", f"\n📦 Encoded Payload:\n{encoded}\n")

    result_box.insert("end", "\n✔ Analysis Completed Successfully\n")

    result_box.configure(state="disabled")

    # Save report
    generate_report_file(payload, encoded, obf1, obf2, obf3, results, method)


# 📄 POPUP REPORT
def view_report():
    if not os.path.exists("report.txt"):
        return

    with open("report.txt", "r") as f:
        content = f.read()

    popup = ctk.CTkToplevel()
    popup.title("Report Viewer")
    popup.geometry("700x500")

    popup.after(100, lambda: popup.focus())

    ctk.CTkLabel(popup, text="📄 Generated Report",
                 font=("Arial", 16, "bold")).pack(pady=10)

    textbox = ctk.CTkTextbox(popup)
    textbox.pack(expand=True, fill="both", padx=10, pady=10)

    textbox.insert("1.0", content)
    textbox.configure(state="disabled")


# 🔄 CLEAR FUNCTION
def clear_all():
    payload_entry.delete(0, "end")
    key_entry.delete(0, "end")
    result_box.configure(state="normal")
    result_box.delete("1.0", "end")
    result_box.configure(state="disabled")


# UI
app = ctk.CTk()
app.title("Payload Encoder Framework")
app.geometry("900x650")

ctk.CTkLabel(app, text="Payload Encoder & Obfuscation Framework",
             font=("Arial", 20, "bold")).pack(pady=20)

frame = ctk.CTkFrame(app)
frame.pack(padx=20, pady=10, fill="x")

payload_entry = ctk.CTkEntry(frame, placeholder_text="Enter payload...", width=400)
payload_entry.pack(pady=10)

encoding_option = ctk.CTkOptionMenu(frame, values=["Base64", "XOR", "ROT13"])
encoding_option.pack(pady=10)

key_entry = ctk.CTkEntry(frame, placeholder_text="XOR Key (if needed)", width=300)
key_entry.pack(pady=10)

ctk.CTkButton(app, text="🚀 Run Analysis", command=run_tool).pack(pady=10)
ctk.CTkButton(app, text="📄 View Report", command=view_report).pack(pady=5)
ctk.CTkButton(app, text="🔄 Clear", command=clear_all).pack(pady=5)

result_box = ctk.CTkTextbox(app, width=800, height=350)
result_box.pack(pady=10)

result_box.configure(state="disabled")

app.mainloop()