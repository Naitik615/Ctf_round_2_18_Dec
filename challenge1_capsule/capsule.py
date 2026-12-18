import hashlib, datetime, zoneinfo
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

data = open("capsule.bin", "rb").read()
iv, ct = data[:16], data[16:]

tz = zoneinfo.ZoneInfo("Asia/Kolkata")
start_ms = int(datetime.datetime(2026, 11, 28, 23, 47, 0, tzinfo=tz).timestamp() * 1000)

for offset in range(60000):
    moment = start_ms + offset
    key = hashlib.sha256(str(moment).encode()).digest()[:16]
    pt = AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
    try:
        unpadded = unpad(pt, 16)
        if b"Shaastra" in unpadded:
            print("Timestamp:", moment)
            print(unpadded.decode())
            break
    except ValueError:
        pass