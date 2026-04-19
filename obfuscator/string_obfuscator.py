import random
import string

def random_insertion(data):
    result = ""
    for char in data:
        result += char + random.choice(string.ascii_letters)
    return result

def split_and_join(data):
    return "+".join([f"'{c}'" for c in data])

def escape_obfuscation(data):
    return "".join([f"\\x{ord(c):02x}" for c in data])