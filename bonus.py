import qrcode
from ft_otp import load_key
import base64

hex_key = load_key("ft_otp.key")
raw_bytes = bytes.fromhex(hex_key)
b32 = base64.b32encode(raw_bytes).decode()
b32 = b32.rstrip('=')

uri = f"otpauth://totp/ft_otp?secret={b32}"
qrcode.make(uri).save("test.png")