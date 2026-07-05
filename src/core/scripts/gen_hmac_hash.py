import secrets


def gen_hmac_hash():
    return secrets.token_hex(32)


if __name__ == "__main__":
    print(gen_hmac_hash())
