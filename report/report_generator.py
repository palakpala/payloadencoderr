def generate_report_file(original, encoded, obf1, obf2, obf3, results, method):
    filename = "report.txt"

    with open(filename, "w") as f:
        f.write("=== Payload Obfuscation Report ===\n\n")

        f.write(f"Original Payload:\n{original}\n\n")
        f.write(f"Encoding Method Used: {method}\n\n")
        f.write(f"Encoded Payload:\n{encoded}\n\n")

        f.write("=== Obfuscated Outputs ===\n\n")

        f.write("1. Random Insertion:\n")
        f.write(obf1 + "\n\n")

        f.write("2. Split & Join:\n")
        f.write(obf2 + "\n\n")

        f.write("3. Escape Sequence:\n")
        f.write(obf3 + "\n\n")

        f.write("=== Detection Results ===\n\n")

        for k, v in results.items():
            f.write(f"{k}: {'DETECTED' if v else 'BYPASSED'}\n")

    print(f"\n📄 Report saved as {filename}")