# import hashlib

# def sha256(text):
#     return hashlib.sha256(text.encode()).hexdigest()

# def merkle_tree(transactions):
#     hashes = [sha256(tx) for tx in transactions]

#     print("Leaf Level:")
#     for h in hashes:
#         print(h)
#     print()

#     while len(hashes) > 1:
#         if len(hashes) % 2 == 1:
#             hashes.append(hashes[-1])

#         new_hashes = []
#         for i in range(0, len(hashes), 2):
#             new_hashes.append(sha256(hashes[i] + hashes[i + 1]))

#         hashes = new_hashes

#         print("Next Level:")
#         for h in hashes:
#             print(h)
#         print()

#     return hashes[0]

# transactions = [
#     "Alice pays Bob 10 BTC",
#     "Bob pays Charlie 5 BTC",
#     "David pays Eva 2 BTC",
#     "Tom pays Jack 7 BTC"
# ]

# print("Merkle Tree:")
# root = merkle_tree(transactions)

# print("Merkle Root:")
# print(root)




import hashlib

# 1. SHA-256 Hash Function
def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


# 2. Create Merkle Tree
def create_merkle_tree(transactions):

    hashes = [sha256(tx) for tx in transactions]

    print("\nLeaf Nodes:")
    
    for h in hashes:
        print(h)

    while len(hashes) > 1:

        if len(hashes) % 2 == 1:
            hashes.append(hashes[-1])

        new_hashes = []

        for i in range(0, len(hashes), 2):
            combined = hashes[i] + hashes[i + 1]
            new_hashes.append(sha256(combined))

        hashes = new_hashes

        print("\nNext Level:")
        for h in hashes:
            print(h)

    return hashes[0]


# 3. Add New Transaction (Node)
def add_node(transactions, new_transaction):

    transactions.append(new_transaction)

    print("\nNew Transaction Added:", new_transaction)

    root = create_merkle_tree(transactions)

    print("\nUpdated Merkle Root:")
    print(root)


# 4. Verify a Transaction (Node)
def verify_node(transactions, transaction, merkle_root):

    if transaction not in transactions:
        print("\nTransaction NOT Found!")
        return False

    new_root = create_merkle_tree(transactions)

    if new_root == merkle_root:
        print("\nTransaction Verified Successfully!")
        return True
    else:
        print("\nTransaction Verification Failed!")
        return False


# Main Program
transactions = [
    "Alice pays Bob 10 BTC",
    "Bob pays Charlie 5 BTC",
    "David pays Eva 2 BTC",
    "Tom pays Jack 7 BTC"
]

# Create Merkle Tree
print("Creating Merkle Tree:")
root = create_merkle_tree(transactions)

print("\nMerkle Root:")
print(root)


# Add New Node
add_node(transactions, "John pays Mike 3 BTC")


# Verify Node
print("\nVerifying Transaction:")

current_root = create_merkle_tree(transactions)

verify_node(
    transactions,
    "Alice pays Bob 10 BTC",
    current_root
)
