import base64

data = open("window.png", "rb").read()
s = data.split(b"\x00")[-2]
for i in range(10):
    try:
        s = base64.b64decode(s)
        print(i + 1, s)
    except Exception:
        break
