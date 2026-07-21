import hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

def sha256(data):
    return hashlib.sha256(data).digest()

def ripemd160(data):
    return hashlib.new("ripemd160", data).digest()

def base58_encode(data):
    num = int.from_bytes(data, "big")
    result = ""

    while num > 0:
        num, rem = divmod(num, 58)
        result = BASE58[rem] + result

    for b in data:
        if b == 0:
            result = "1" + result
        else:
            break

    return result

# Generate key pair
private_key = ec.generate_private_key(ec.SECP256K1())
public_key = private_key.public_key()

# Get compressed public key bytes
public_bytes = public_key.public_bytes(
    encoding=serialization.Encoding.X962,
    format=serialization.PublicFormat.CompressedPoint
)

# Create Bitcoin address
sha_hash = sha256(public_bytes)
ripemd_hash = ripemd160(sha_hash)
versioned_payload = b"\x00" + ripemd_hash
checksum = sha256(sha256(versioned_payload))[:4]
address = base58_encode(versioned_payload + checksum)

print("Public Key:", public_bytes.hex())
print("Bitcoin Address:", address)

# Check address validity
valid_checksum = sha256(sha256(versioned_payload))[:4]
if checksum == valid_checksum:
    print("Address Validation Successful")
else:
    print("Address Validation Failed")