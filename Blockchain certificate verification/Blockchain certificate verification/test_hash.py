import hashlib

# Test hash generation
data = 'sriram s' + 'IT' + 'A+'
cert_hash = hashlib.sha256(data.encode()).hexdigest()
print(f"Generated Hash: {cert_hash}")
print(f"Expected Hash:  5251177ce0afdcb05f67305b73e6f4dbda1ccf146cf64b8ddb910d59b2a053c1")
print(f"Match: {cert_hash == '5251177ce0afdcb05f67305b73e6f4dbda1ccf146cf64b8ddb910d59b2a053c1'}")

# Test Merkle Tree with single certificate
from backend.merkle_tree import MerkleTree

certificates = [cert_hash]
tree = MerkleTree(certificates)
root = tree.get_root_hash()
proof = tree.get_proof(cert_hash)

print(f"\nMerkle Root: {root}")
print(f"Proof Length: {len(proof)}")
print(f"Verification: {tree.verify_proof(cert_hash, proof, root)}")
