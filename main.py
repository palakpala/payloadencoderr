from encoder.base64_encoder import encode_base64
from encoder.xor_encoder import xor_encode
from encoder.rot13_encoder import rot13_encode

from obfuscator.string_obfuscator import random_insertion, split_and_join, escape_obfuscation
from evasion.detector import detect
from report.report_generator import generate_report_file


def main():
    print("=== Payload Encoder & Obfuscation Framework ===")

    payload = input("\nEnter your payload: ")

    print("\nChoose Encoding Method:")
    print("1. Base64")
    print("2. XOR")
    print("3. ROT13")

    choice = input("Enter choice: ")

    # Encoding
    if choice == "1":
        transformed = encode_base64(payload)
        method = "Base64"

    elif choice == "2":
        key = input("Enter XOR key: ")
        transformed = xor_encode(payload, key)
        method = "XOR"

    elif choice == "3":
        transformed = rot13_encode(payload)
        method = "ROT13"

    else:
        print("Invalid choice")
        return

    # 🔥 Multiple Obfuscations
    obf1 = random_insertion(transformed)
    obf2 = split_and_join(transformed)
    obf3 = escape_obfuscation(transformed)

    # Detection
    original_detected = detect(payload)

    results = {
        "Random Insertion": detect(obf1),
        "Split & Join": detect(obf2),
        "Escape Sequence": detect(obf3)
    }

    # 📊 Display Results
    print("\n=== COMPARISON RESULTS ===")
    print("Original Detection:", "DETECTED ❌" if original_detected else "BYPASSED ✅")

    print("\n--- Obfuscation Results ---")
    for k, v in results.items():
        print(f"{k}: {'DETECTED ❌' if v else 'BYPASSED ✅'}")

    # 📄 Save Report
    generate_report_file(payload, transformed, obf1, obf2, obf3, results, method)


if __name__ == "__main__":
    main()