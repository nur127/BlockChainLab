import hashlib 
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.exceptions import InvalidSignature

message = b"Hellow Bangladesh"

def sha256(msg):
    return hashlib.sha256(msg).hexdigest()
hash_message = sha256(message)

print("Message : ",message.decode(),"\n")
print("Hash Value : ",hash_message,"\n")

# Generate Key 
private_key = rsa.generate_private_key(public_exponent=65537,key_size=2048)
public_key = private_key.public_key();

# Sign The Message 
signature = private_key.sign(
    message,
    padding.PKCS1v15(),
    hashes.SHA256()
)

print("Digital Signature : ",signature.hex(),"\n");

# Verify 
try : 
    public_key.verify(
        signature,
        message,
        padding.PKCS1v15(),
        hashes.SHA256()
    )

    print("Signature is Verified Successfully \n")

except InvalidSignature:
    print("Verification Failed !")
