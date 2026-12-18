import string

target = bytes.fromhex("29ef35eb492ce61bea3124")
enc_flag = bytes.fromhex("015c39473d046b1d771a327b590f07347d4979a38bae8283c9c384bfece298e9")

alphabet = set((string.ascii_uppercase + string.digits).encode())

for first in sorted(alphabet):
    key = [first]
    valid = True

    for t in target:
        nxt = (t - 3 * key[-1]) & 0xFF
        if nxt not in alphabet:
            valid = False
            break
        key.append(nxt)

    if not valid:
        continue

    xor_val = 0
    for b in key:
        xor_val ^= b

    if xor_val == 0x09:
        key_bytes = bytes(key)
        flag = bytes(
            (enc_flag[i] ^ key_bytes[i % 12] ^ (7 * i)) & 0xFF
            for i in range(len(enc_flag))
        )
        print("Key:", key_bytes.decode())
        print("Flag:", flag.decode())