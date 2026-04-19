import codecs

def rot13_encode(data):
    return codecs.encode(data, 'rot_13')