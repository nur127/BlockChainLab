import hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

BASE58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

def sha256(data):
    return hashlib.sha256(data).digest()

def ripemd160(data):
    return hashlib.new("ripemd160", data).digest()

def base58_encode(data):
    num = int.from_bytes(data, "big")
    encoded = ""

    while num > 0:
        num, rem = divmod(num, 58)
        encoded = BASE58_ALPHABET[rem] + encoded

    leading_zeros = 0
    for byte in data:
        if byte == 0:
            leading_zeros += 1
        else:
            break

    return "1" * leading_zeros + encoded

def base58_decode(text):
    num = 0
    for char in text:
        num = num * 58 + BASE58_ALPHABET.index(char)

    data = num.to_bytes((num.bit_length() + 7) // 8, "big") if num else b""
    leading_ones = len(text) - len(text.lstrip("1"))
    return b"\x00" * leading_ones + data

def private_key_to_public_key(private_key_hex):
    private_key_hex = private_key_hex.strip().replace("0x", "")

    if len(private_key_hex) % 2 == 1:
        private_key_hex = "0" + private_key_hex

    if len(private_key_hex) < 64:
        private_key_hex = private_key_hex.zfill(64)

    private_value = int(private_key_hex, 16)
    private_key = ec.derive_private_key(private_value, ec.SECP256K1())
    public_key = private_key.public_key()

    return public_key.public_bytes(
        encoding=serialization.Encoding.X962,
        format=serialization.PublicFormat.UncompressedPoint
    )

def public_key_to_address(public_key_bytes):
    sha_hash = sha256(public_key_bytes)
    hash160 = ripemd160(sha_hash)

    version_byte = b"\x00"
    payload = version_byte + hash160
    checksum = sha256(sha256(payload))[:4]

    address = base58_encode(payload + checksum)
    return address, payload, checksum

def decode_and_validate_address(address):
    decoded = base58_decode(address)

    payload = decoded[:-4]
    given_checksum = decoded[-4:]
    expected_checksum = sha256(sha256(payload))[:4]

    return decoded, given_checksum == expected_checksum

# Example data from your prompt
private_key_hex = "0C28FCA386C7A227600B2FE50B7CAE11EC86D3BF1FBE471BE89827E19D72AA1"
expected_address = "16UwLL9Risc3QfPqBUvKofHmBQ7wMtjvM"

# Part 1: Private Key -> Public Key
public_key_bytes = private_key_to_public_key(private_key_hex)

# Part 2: Public Key -> Address
bitcoin_address, payload, checksum = public_key_to_address(public_key_bytes)

# Part 3: Decode & Validate
decoded_bytes, is_valid = decode_and_validate_address(expected_address)

print("Private Key (hex):", private_key_hex.zfill(64))
print("Public Key (hex):", public_key_bytes.hex())
print("Bitcoin Address:", bitcoin_address)
print("Matches Expected Address:", bitcoin_address == expected_address)

print("\nDecoded Address (hex):", decoded_bytes.hex())
print("Address Validation:", "Successful" if is_valid else "Failed")