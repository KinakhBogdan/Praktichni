import qrcode


def qrcode_make(data="https://github.com", filename="qr.png"):
    qrcode.make(data).save(filename)
    return f"QR-код збережено: {filename}"
