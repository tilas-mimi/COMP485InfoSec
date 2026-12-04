def rail_fence_2(text):
    rail1 = text[0::2]
    rail2 = text[1::2]
    cipher = rail1 + rail2

    mid = (len(cipher) + 1) // 2
    r1, r2 = cipher[:mid], cipher[mid:]
    decrypted = "".join(
        (r1[i] if i < len(r1) else "") + (r2[i] if i < len(r2) else "")
        for i in range(mid)
    )

    print("Rail 1:", rail1)
    print("Rail 2:", rail2)
    print("Ciphertext:", cipher)
    print("Decrypted:", decrypted)

if __name__ == "__main__":
    msg = input("Enter plaintext: ")
    rail_fence_2(msg)
