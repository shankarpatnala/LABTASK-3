import hashlib
import random
from math import gcd

def is_prime(n, k=20):
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0: return False
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits):
    while True:
        candidate = random.getrandbits(bits)
        candidate |= (1 << bits - 1) | 1
        if is_prime(candidate):
            return candidate

def generate_keys(bits=1024):
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2
    d = pow(e, -1, phi)
    return (n, e, d)

def rsa_sign(message: bytes, d, n):
    h = hashlib.sha256(message).digest()
    h_int = int.from_bytes(h, "big")
    return pow(h_int, d, n)

def rsa_verify(message: bytes, signature, e, n):
    h = hashlib.sha256(message).digest()
    h_int = int.from_bytes(h, "big")
    recovered = pow(signature, e, n)
    return h_int == recovered

if __name__ == "__main__":
    print("Generating RSA keys...")
    n, e, d = generate_keys(1024)

    message = b"Important document to sign."
    sig = rsa_sign(message, d, n)
    print("Signature (int):", sig)

    ok = rsa_verify(message, sig, e, n)
    print("Signature valid?", ok)

    # Tampered message
    tampered = b"Important document to sign!!"
    print("Tampered valid?", rsa_verify(tampered, sig, e, n))
