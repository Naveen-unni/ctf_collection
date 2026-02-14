import hashlib

def str_xor(secret, key):
    new_key = key
    i = 0
    while len(new_key) < len(secret):
        new_key += key[i]
        i = (i + 1) % len(key)
    return "".join(chr(ord(s) ^ ord(k)) for s, k in zip(secret, new_key))

FLAG = "flag{flag34_CeA_2W}"
PASSWORD = "973a"

# Encrypt flag
enc_flag = str_xor(FLAG, PASSWORD)
with open("flag.enc", "wb") as f:
    f.write(enc_flag.encode())

# Hash password
m = hashlib.md5()
m.update(PASSWORD.encode())
with open("pw.hash", "wb") as f:
    f.write(m.digest())

print("✔ flag.enc and pw.hash generated")

