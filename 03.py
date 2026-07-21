import hashlib
def sha256(tx):
    return hashlib.sha256(tx.encode()).hexdigest()

def merkel_tree(trns):
    hashes = [sha256(tx) for tx in trns]

    print("Leave node ")

    for hash in hashes:
        print(hash)
    print()

    while len(hashes>1):
        if(len(hashes) % 2 == 1):
            hashes.append(hashes[-1])
        
        
