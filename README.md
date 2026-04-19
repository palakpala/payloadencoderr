# Custom Payload Encoder & Obfuscation Framework

## Overview

The Custom Payload Encoder & Obfuscation Framework is a Python-based cybersecurity project developed to study how payloads can be transformed to evade basic signature-based detection systems in a controlled and ethical lab environment.

This project demonstrates how encoding and obfuscation techniques can change the appearance of payloads and affect detection outcomes.

---

## Features

### Encoding Techniques
- Base64 Encoding and Decoding
- XOR Encoding (User-defined key)
- ROT13 Encoding

### Obfuscation Techniques
- Random Character Insertion
- Split and Join Obfuscation
- Escape Sequence Obfuscation

### Evasion Testing
- Simulated signature-based detection
- Original vs Obfuscated payload comparison
- Detection success/failure analysis
- Best technique identification

### GUI Features
- CustomTkinter graphical interface
- Run Analysis button
- View Report popup
- Clear/Reset function
- Interactive analysis output

### Reporting
- Automated report generation
- Report saved as report.txt
- Popup report viewer

---

## Technologies Used

- Python
- Kali Linux
- Visual Studio Code
- CustomTkinter

Libraries:
- base64
- random
- os

---

## Project Structure

payload_encoder/
?
??? encoder/
??? evasion/
??? obfuscator/
??? report/
??? samples/
?
??? gui_ctk.py
??? main.py
??? requirements.txt
??? README.md

---

## Installation

Clone repository:
git clone https://github.com/yourusername/payload_encoder.git
cd payload_encoder
```

Create virtual environment:

python3 -m venv venv
source venv/bin/activate

## Run Project
Launch GUI:

python gui_ctk.py


## Example Workflow

1. Enter payload

Example:

```text
malware
```

2. Select encoding:
- Base64
- XOR
- ROT13

3. Click Run Analysis

4. View:
- Detection Results
- Obfuscation Results
- Best Technique

5. Open generated report

---

## Sample Output

BEFORE (Original): DETECTED

Random Insertion: BYPASSED

Split & Join: BYPASSED

Escape Sequence: BYPASSED

Best Technique:

Random Insertion

---

## Learning Outcomes

This project demonstrates:

- Payload transformation techniques
- Obfuscation methods
- Signature evasion testing
- Limitations of basic static detection
- Offensive and defensive cybersecurity concepts

---

## Author

Palak Pala

Cyber Security Intern