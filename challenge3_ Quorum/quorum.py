import csv, quorum

def read_shares(path):
    with open(path) as f:
        return {int(r["hour"]): bytes.fromhex(r["share"]) for r in csv.DictReader(f)}

meera = read_shares("shares_meera.csv")
kabir = read_shares("shares_kabir.csv")

x1, x2 = 2, 5
x1_2, x2_2 = quorum.gmul(x1, x1), quorum.gmul(x2, x2)
alpha = quorum.gmul(x2_2, quorum.ginv(x1_2 ^ x2_2))
beta = 1 ^ alpha

alpha2 = quorum.gmul(x2, quorum.ginv(x1 ^ x2))
beta2 = 1 ^ alpha2

key_bytes = []
for i in range(32):
    impossible = set()
    for h in meera:
        y1, y2 = meera[h][i], kabir[h][i]
        impossible.add(quorum.gmul(alpha, y1) ^ quorum.gmul(beta, y2))
        impossible.add(quorum.gmul(alpha2, y1) ^ quorum.gmul(beta2, y2))
    remaining = [b for b in range(256) if b not in impossible]
    key_bytes.append(remaining[0])

key = bytes(key_bytes)
print("Recovered key:", key.hex())
print(quorum.unseal(open("vault.enc", "rb").read(), key).decode())