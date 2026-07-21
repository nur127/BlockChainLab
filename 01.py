import hashlib

def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


# Deterministoc
text1 = "Hellow"
text2 = "Hellow"

digest1 = sha256(text1)
digest2 = sha256(text2)
print("Message : ",text1 , " Digest1 : ",digest1)
print("Message : ",text2 , " Digest2 : ",digest1)

if(digest1 == digest2):
    print("The Hash Value are same \n")
else:
    print("The hash value are different \n")


# Avalance Effect 
text1 = "Hello"
text2 = "Hellow"

digest1 = sha256(text1)
digest2 = sha256(text2)
print("Message : ",text1 , " Digest1 : ",digest1)
print("Message : ",text2 , " Digest2 : ",digest1)

if(digest1 == digest2):
    print("The Hash Value are same \n")
else:
    print("The hash value are different by avalance effect \n")

# Fixed Length
text1 = "Hellowwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwjskkjsjddbddk"
text2 = "Hellow"

digest1 = sha256(text1)
digest2 = sha256(text2)
print("Message : ",text1 , " Digest1 : ",digest1)
print("Message : ",text2 , " Digest2 : ",digest1)

if(len(digest1)== len(digest2)):
    print("The Hash Length are same \n")
else:
    print("The hash Length are different \n")