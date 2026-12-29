#!/usr/bin/env python3

import re
import argparse
import time
import sys

def parse_args():
    parser = argparse.ArgumentParser(
        prog='ft_otp',
        description='This is an TOTP program be capable of generating ephemeral passwords from a master key.'
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-g', metavar='KEY_FILE', help='Store a hexadecimal key of at least 64 characters')
    group.add_argument('-k', metavar='ENCRYPTED_FILE', help='Generates a new temporary password based on the key given as argument and prints it on the standard output.')
    return parser.parse_args()


def generateHOTP(key, steps, return_digits, crypto):
    pass


def save_key(path):
    with open(path) as f:
        s = f.read().strip()

    if len(s) < 64 or len(s) %2 or not re.fullmatch(r"[0-9a-fA-F]+", s):
        sys.exit("./ft_otp: error: key must be 64 hexadecimal characters.")
    
    t0 = 0
    x = 30
    steps = '0'
    t = (int(time.time()) - 0) // x
    steps  = hex(t).upper()
    while len(steps) < 16:
        steps = '0' + steps
    # print(steps)
    generateHOTP(s, steps, "6")
     
    

def print_opt():
    pass


def main():
    args = parse_args()
    if args.g:
        save_key(args.g)
    elif args.k:
        print_opt()

if __name__ == '__main__':
    main()