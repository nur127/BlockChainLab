import hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

# Base58 Alphabet
BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

# SHA256 Function
def sha256(data):
    return hashlib.sha256(data).digest()

# RIPEMD160 Function
def ripemd160(data):
    return hashlib.new("ripemd160", data).digest()

# Base58 Encode Function
def base58_encode(data):

    number = int.from_bytes(data, "big")
    result = ""

    while number > 0:
        number, rem = divmod(number, 58)
        result = BASE58[rem] + result

    # Add '1' for leading zero bytes
    for byte in data:
        if byte == 0:
            result = "1" + result
        else:
            break

    return result

# Step 1: Private Key

private_key_hex = "0C28FCA386C7A227600B2FE50B7CAE11EC86D3BF1FBE471BE89827E19D72AA1"

print("Private Key:")
print(private_key_hex)

# Step 2: Generate Public Key

private_key = ec.derive_private_key(
    int(private_key_hex, 16),
    ec.SECP256K1()
)

public_key = private_key.public_key()

public_key_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.X962,
    format=serialization.PublicFormat.UncompressedPoint
)

print("\nPublic Key:")
print(public_key_bytes.hex())

# Step 3: SHA256

sha_hash = sha256(public_key_bytes)

print("\nSHA256:")
print(sha_hash.hex())

# Step 4: RIPEMD160

hash160 = ripemd160(sha_hash)

print("\nHash160:")
print(hash160.hex())

# Step 5: Add Version Byte

version = b'\x00'

payload = version + hash160

print("\nPayload:")
print(payload.hex())

# Step 6: Generate Checksum

hash1 = sha256(payload)
hash2 = sha256(hash1)

checksum = hash2[:4]

print("\nChecksum:")
print(checksum.hex())

# Step 7: Generate Bitcoin Address

address = base58_encode(payload + checksum)

print("\nBitcoin Address:")
print(address)

# Step 8: Validate Address

new_checksum = sha256(sha256(payload))[:4]

print("\nValidation:")

if checksum == new_checksum:
    print("Address is VALID")
else:
    print("Address is INVALID")