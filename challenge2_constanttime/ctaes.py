import ctaes

def bytes_to_bits(b):
    return [(byte >> bit) & 1 for byte in b for bit in range(8)]

def bits_to_bytes(bits):
    return bytes(sum(bits[8*i + bit] << bit for bit in range(8)) for i in range(len(bits) // 8))

def enc_raw(pt, key):
    return ctaes.encrypt_block(pt, ctaes.expand_key(key))

zero = b"\x00" * 16
c0 = bytes_to_bits(enc_raw(zero, zero))

cols = []
for j in range(128):
    k_bits = [0] * 128
    k_bits[j] = 1
    y = bytes_to_bits(enc_raw(zero, bits_to_bytes(k_bits)))
    cols.append([y[i] ^ c0[i] for i in range(128)])

memo_pt = open("memo.txt", "rb").read()
memo_ct = open("memo.txt.enc", "rb").read()
rhs = [a ^ b for a, b in zip(bytes_to_bits(memo_ct[:16]), bytes_to_bits(enc_raw(memo_pt[:16], zero)))]

mat = [[cols[j][i] for j in range(128)] + [rhs[i]] for i in range(128)]
pivots, r = [-1] * 128, 0
for c in range(128):
    piv = next((i for i in range(r, 128) if mat[i][c]), None)
    if piv is None: continue
    mat[r], mat[piv] = mat[piv], mat[r]
    for i in range(128):
        if i != r and mat[i][c]:
            mat[i] = [a ^ b for a, b in zip(mat[i], mat[r])]
    pivots[c] = r
    r += 1

key = bits_to_bytes([mat[pivots[c]][128] if pivots[c] != -1 else 0 for c in range(128)])
print("Recovered key:", key.hex())
print(ctaes.decrypt_ecb(open("vault.txt.enc", "rb").read(), key).decode())