def detect(payload):
    signatures = ["malware", "virus", "malicious"]

    for sig in signatures:
        if sig in payload.lower():
            return True
    return False