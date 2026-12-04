def rotl8(byte, shift):
    shift %= 8
    return ((byte << shift) | (byte >> (8 - shift))) & 0xFF

def rotr8(byte, shift):
    shift %= 8
    return ((byte >> shift) | (byte << (8 - shift))) & 0xFF

def bitwise_caesar(text, key):
    cleaned = "".join(text.split())
    ascii_vals = [ord(c) for c in cleaned]
    binary_vals = [f"{b:08b}" for b in ascii_vals]
    enc_bytes = [rotl8(b, key) for b in ascii_vals]
    enc_bits = [f"{b:08b}" for b in enc_bytes]
    dec_text = "".join(chr(rotr8(b, key)) for b in enc_bytes)

    print("Cleaned:", cleaned)
    print("ASCII:", ascii_vals)
    print("Initial Binary:", " | ".join(binary_vals))
    print("Encrypted (Bits):", " ".join(enc_bits))
    print("Decrypted:", dec_text)

if __name__ == "__main__":
    msg = input("Enter plaintext: ")
    k = int(input("Enter bit shift key (1-7): "))
    bitwise_caesar(msg, k)
