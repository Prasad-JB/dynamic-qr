import qrcode

url = "https://Prasad JB.hf.space/qr"
img = qrcode.make(url)
img.save("static/qr.png")
