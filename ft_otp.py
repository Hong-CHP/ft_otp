#!/usr/bin/env python3

import re
import argparse
import time
import sys
import hashlib
import hmac
import base64
import os
from pathlib import Path
from dotenv import load_dotenv
from cryptography.fernet import Fernet, InvalidToken

# 1. Product 64 hex chars
# openssl rand -hex 32 | tr -d '\n' > key.hex

# 2. parser args: save key / load key
# 3. load dotenv aend get env, encode secret to hex than fernet save in ft_otp.key
# 4. read ft_otp.key than generate HTOP and print


load_dotenv(Path(__file__).resolve().parent / ".env")

def parse_args():
    parser = argparse.ArgumentParser(
        prog='ft_otp',
        description='This is an TOTP program be capable of generating ephemeral passwords from a master key.'
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-g', metavar='KEY_FILE', help='Store a hexadecimal key of at least 64 characters')
    group.add_argument('-k', metavar='ENCRYPTED_FILE', help='Generates a new temporary password based on the key given as argument and prints it on the standard output.')
    return parser.parse_args()


def generateHOTP(key, steps, return_digits=6):
    msg  = steps.to_bytes(8, "big")
    k = bytes.fromhex(key)

    obj = hmac.new(k, msg, hashlib.sha1)
    hash = obj.digest()
    offset = hash[-1] & 0xf

    binary = (hash[offset] & 0x7f) << 24 | (hash[offset + 1] & 0xff) << 16 | (hash[offset + 2] & 0xff) << 8 | hash[offset + 3] & 0xff
    otp = binary % (10 ** return_digits)
    ret = str(otp)
    while (len(ret) < return_digits):
        ret = "0" + ret
    return ret


def make_fernet():
    secret = os.environ.get("SECRET")
    k = hashlib.sha256(secret.encode()).digest()
    return Fernet(base64.urlsafe_b64encode(k))


def load_key(path):
    with open(path, 'rb') as f:
        data = f.read()
    try:
        return make_fernet().decrypt(data).decode()
    except InvalidToken:
        sys.exit("./ft_otp: error: key file corrupted")


def save_key(path):
    with open(path, 'rb') as f:
        s = f.read().strip()

    if len(s) < 64 or len(s) %2 or not re.fullmatch(rb"[0-9a-fA-F]+", s):
        sys.exit("./ft_otp: error: key must be 64 hexadecimal characters.")

    with open("ft_otp.key", 'wb') as f:
        f.write(make_fernet().encrypt(s))
    print("Key was successfully saved in ft_otp.key.")
    

def print_opt(key):
    x = 30
    t = (int(time.time()) - 0) // x
    
    return generateHOTP(key, t)


def main():
    args = parse_args()
    if args.g:
        save_key(args.g)
    elif args.k:
        key = load_key(args.k)
        ret = print_opt(key)
        print(ret)
        # generate_qrcode(ret)


if __name__ == '__main__':
    try:
        main()
    except OSError as e:
        sys.exit(f"./ft_otp: error: {e}")