# Project Report

## Title
Mini Blockchain using SHA-256, Merkle Tree and Proof of Work

## Objective
To implement a simple blockchain in Python and demonstrate how cryptographic hashes, Merkle trees, block linking, mining, JSON persistence and validation work together.

## Implementation
1. `hash_utils.py` implements SHA-256 using Python's standard `hashlib` module. The function accepts text and returns a 64-character hexadecimal digest.
2. `merkle.py` imports `sha256_hash` from `hash_utils.py`. It hashes transactions, combines pairs of hashes, and repeats until one Merkle root remains. If a level has an odd number of hashes, its last hash is duplicated.
3. `block.py` defines a block and a blockchain. Each block stores its index, timestamp, transactions, previous block hash, Merkle root, nonce and own hash. Mining searches for a nonce that makes the block hash begin with the configured number of zeroes.
4. The blockchain can be saved to and loaded from a JSON file. Validation recalculates hashes, checks Merkle roots, verifies previous-hash links and checks proof of work.
5. `main.py` provides a console menu to use the components.

## Testing
The unit tests check the standard SHA-256 result for `abc`, digest length, Merkle roots, mining, chain validation, JSON save/load and detection of modified transactions.

## Conclusion
The project demonstrates the basic relationship between hashing, Merkle trees and blockchain integrity. Changing transaction data changes the Merkle root and block hash, which causes validation to fail unless the affected blocks are mined again.

## Limitations
This project is educational. It does not implement networking, wallets, digital signatures, consensus between multiple nodes or production-grade security and storage.
