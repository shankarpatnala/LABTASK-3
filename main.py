import random
from math import gcd

# Miller-Rabin primality test
def is_prime(n, k=20):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    # Write n-1 as 2^r * d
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
        candidate |= (1 << bits - 1) | 1  # ensure odd, MSB = 1
        if is_prime(candidate):
            return candidate

def generate_keys(bits=1024):
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        # fallback: find another e
        e = 3
        while gcd(e, phi) != 1:
            e += 2
    d = pow(e, -1, phi)
    return (n, e, d)

def encrypt(m, e, n):
    return pow(m, e, n)

def decrypt(c, d, n):
    return pow(c, d, n)

if __name__ == "__main__":
    print("Generating RSA keys (1024 bits)...")
    n, e, d = generate_keys(1024)
    print(f"Public key: (n={n}, e={e})")
    print(f"Private key: (d={d})")

    plaintext = "Hello RSA from SHANKAR"
    m = int.from_bytes(plaintext.encode(), "big")

    c = encrypt(m, e, n)
    print(f"Ciphertext: {c}")

    m_recovered = decrypt(c, d, n)
    recovered_bytes = m_recovered.to_bytes((m_recovered.bit_length() + 7) // 8, "big")
    print("Recovered:", recovered_bytes.decode())
